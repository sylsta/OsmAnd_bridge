#! python3  # noqa: E265

"""
/***************************************************************************
 OsmAnd bridge
                                 A QGIS plugin
 Import tracks, favorites, itinerary and AV notes from OsmAnd
                              -------------------
        begin                : 2022-04-10
        copyright            : (C) 2022-2026 by Sylvain Théry - UMR 5281 ART-Dev
        email                : sylvain.thery@cnrs.fr
 ***************************************************************************/

/***************************************************************************
 *                                                                         *
 *   This program is free software; you can redistribute it and/or modify  *
 *   it under the terms of the GNU General Public License as published by  *
 *   the Free Software Foundation; either version 2 of the License, or     *
 *   (at your option) any later version.                                   *
 *                                                                         *
 ***************************************************************************/

Main plugin module.
"""

# standard
import os
import socket
from datetime import datetime

# PyQGIS
from qgis.core import (
    Qgis,
    QgsApplication,
    QgsCoordinateReferenceSystem,
    QgsCoordinateTransform,
    QgsCsException,
    QgsProject,
    QgsRasterLayer,
    QgsRectangle,
    QgsSettings,
)
from qgis.PyQt.QtCore import QCoreApplication, QLocale, Qt, QTranslator, QUrl
from qgis.PyQt.QtGui import QDesktopServices, QGuiApplication, QIcon
from qgis.PyQt.QtWidgets import QAction, QProgressBar, QPushButton

# project
from .__about__ import DIR_PLUGIN_ROOT, __icon_path__, __title__, __uri_documentation__, __version__
from .core.favorites import find_favorites_files
from .core.geopackage import create_empty_geopackage
from .core.import_process import (
    GPX_KIND_FAVORITES,
    GPX_KIND_ITINERARY,
    GPX_KIND_TRACK,
    add_imported_layers,
    move_to_group,
    warn_avnotes_without_location,
)
from .core.import_task import JOB_AVNOTES, ImportJob, OsmAndImportTask
from .core.tracks import track_layer_prefix, unique_name
from .gui.dlg_import import OsmAndBridgeImportDialog
from .gui.dlg_settings import PlgOptionsFactory
from .toolbelt import PlgLogger, PlgOptionsManager
from .toolbelt.qgis_compat import null_rectangle


class OsmAndBridge:
    """QGIS Plugin Implementation.

    The class name is kept as is: it is the translation context of the
    strings already translated in resources/i18n/*.ts.
    """

    def __init__(self, iface):
        """Constructor.

        :param iface: An interface instance that will be passed to this class which
            provides the hook by which you can manipulate the QGIS application at run time.
        :type iface: QgsInterface
        """
        self.iface = iface
        self.project = QgsProject.instance()
        self.plugin_dir = str(DIR_PLUGIN_ROOT)
        self.plugin_name = __title__
        self.log = PlgLogger.log

        # online help
        # online help (MkDocs on Read the Docs): English at the root, other languages in /<lang>/
        self.help_url_website = __uri_documentation__
        self.help_languages = ("fr",)

        # print version number in console and log panel
        self.log(message=f"{__title__} {__version__} loaded", log_level=Qgis.Info)

        PlgOptionsManager.remove_obsolete_settings()
        if PlgOptionsManager.get_value_from_key("debug_mode", default=False, exp_type=bool):
            self._start_remote_debugger()

        # translation
        self.locale: str = (QgsSettings().value("locale/userLocale", QLocale().name()) or "en")[0:2]
        locale_path = DIR_PLUGIN_ROOT / "resources" / "i18n" / f"OsmAnd_bridge_{self.locale}.qm"
        if locale_path.exists():
            self.translator = QTranslator()
            self.translator.load(str(locale_path))
            QCoreApplication.installTranslator(self.translator)

        # Declare instance attributes
        self.actions = []
        self.menu = self.tr("&OsmAnd bridge")
        self.menu_obj = None
        self.options_factory = None
        self.first_start = None
        #: import running in the background (OsmAndImportTask), None when idle
        self.import_task = None
        self._progress_slot = None
        self._project_changed = False
        self._project_was_empty = False

        # Add a toolbar
        self.toolbar = self.iface.addToolBar("OsmAnd bridge")
        self.toolbar.setObjectName("OsmAnd bridge")

    def _start_remote_debugger(self) -> None:
        """Attach to a PyCharm remote debug server (settings > debug mode)."""
        self.log(message="Trying to run into debug mode", log_level=Qgis.Info)
        try:
            import pydevd_pycharm
        except ImportError:
            self.log(message="pydevd_pycharm package not found", log_level=Qgis.Critical)
            return
        try:
            pydevd_pycharm.settrace("localhost", port=53100, stdoutToServer=True, stderrToServer=True, suspend=False)
            self.log(message="Debugging into PyCharm", log_level=Qgis.Info)
        except Exception:
            self.log(message="No python remote debug server", log_level=Qgis.Warning)

    def tr(self, message: str) -> str:
        """Get the translation for a string using Qt translation API.

        :param message: string to be translated.
        :type message: str
        :returns: Translated version of message.
        :rtype: str
        """
        return QCoreApplication.translate("OsmAndBridge", message)

    def initGui(self) -> None:  # noqa: N802
        """Create the menu entries and toolbar icons inside the QGIS GUI."""
        icon = QIcon(str(__icon_path__))

        # settings page within the QGIS preferences dialog
        self.options_factory = PlgOptionsFactory()
        self.iface.registerOptionsWidgetFactory(self.options_factory)

        # Menu with an icon on the menu name itself, in the Plugins menu
        self.menu_obj = self.iface.pluginMenu().addMenu(icon, self.menu)

        # 'Import' entry
        import_action = QAction(
            icon, self.tr("Import tracks, favorites, itinerary and AV notes"), self.iface.mainWindow()
        )
        import_action.triggered.connect(self.run)
        self.menu_obj.addAction(import_action)
        self.toolbar.addAction(import_action)
        self.actions.append(import_action)

        # 'Settings' entry: opens the plugin page of the QGIS options dialog
        settings_action = QAction(
            QgsApplication.getThemeIcon("console/iconSettingsConsole.svg"),
            self.tr("Settings"),
            self.iface.mainWindow(),
        )
        settings_action.triggered.connect(lambda: self.iface.showOptionsDialog(currentPage=f"mOptionsPage{__title__}"))
        self.menu_obj.addAction(settings_action)
        self.actions.append(settings_action)

        # 'Reset settings' entry
        reset_action = QAction(
            QgsApplication.getThemeIcon("mActionUndo.svg"),
            self.tr("Reset saved settings"),
            self.iface.mainWindow(),
        )
        reset_action.triggered.connect(self.remove_config_file)
        self.menu_obj.addAction(reset_action)
        self.actions.append(reset_action)

        # 'Help' entry, in the plugin menu and in the QGIS Help > Plugins menu
        help_action = QAction(
            QgsApplication.getThemeIcon("mActionHelpContents.svg"), self.tr("Help"), self.iface.mainWindow()
        )
        help_action.triggered.connect(self.show_help_website)
        self.menu_obj.addAction(help_action)
        self.actions.append(help_action)

        help_plugin_menu = QAction(icon, self.plugin_name, self.iface.mainWindow())
        help_plugin_menu.triggered.connect(self.show_help_website)
        self.iface.pluginHelpMenu().addAction(help_plugin_menu)
        self.actions.append(help_plugin_menu)

        self.first_start = True

    def show_help_website(self) -> None:
        """Open the online documentation in the user language when available."""
        language = f"{self.locale}/" if self.locale in self.help_languages else ""
        QDesktopServices.openUrl(QUrl(f"{self.help_url_website}{language}"))

    def remove_config_file(self) -> None:
        """Restore default settings (formerly: delete settings.json)."""
        PlgOptionsManager.reset()
        self.log(message=self.tr("Reset saved settings"), log_level=Qgis.Info, push=True)

    def unload(self) -> None:
        """Remove the plugin menu items, icons and settings page from QGIS GUI."""
        # an import still running would call back an unloaded plugin
        if self.import_task is not None:
            self.import_task.on_finished = None
            self.import_task.cancel()
            self.import_task = None
            self._disconnect_project()

        if self.options_factory is not None:
            self.iface.unregisterOptionsWidgetFactory(self.options_factory)
            self.options_factory = None

        if self.menu_obj is not None:
            self.iface.pluginMenu().removeAction(self.menu_obj.menuAction())
            self.menu_obj.deleteLater()
            self.menu_obj = None

        for action in self.actions:
            self.iface.removeToolBarIcon(action)
            self.iface.pluginHelpMenu().removeAction(action)
        self.actions = []

        self.toolbar.deleteLater()
        del self.toolbar

    @staticmethod
    def _has_osm_background() -> bool:
        """Tell whether the project already holds an OpenStreetMap tile layer."""
        for layer in QgsProject.instance().mapLayers().values():
            if layer.providerType() == "wms" and "tile.openstreetmap.org" in layer.source():
                return True
        return False

    def _push_error(self, message: str) -> None:
        """Clear the message bar, then log and show a critical message."""
        PlgLogger.clear_message_bar()
        self.log(message=message, log_level=Qgis.Critical, push=True)

    def run(self) -> None:
        """Launch import dialog and import OsmAnd data if found."""
        if self.import_task is not None:
            self.log(
                message=self.tr("An OsmAnd import is already running: wait for its end, or cancel it."),
                log_level=Qgis.Warning,
                push=True,
            )
            return
        self.dlg_import = OsmAndBridgeImportDialog()

        # show the dialog and run its event loop
        self.dlg_import.show()
        result = self.dlg_import.exec()
        QGuiApplication.restoreOverrideCursor()
        if not result:
            return

        # empty extent, updated when adding layers
        self.extent = null_rectangle()
        # a project without layers is zoomed on the imported data; another one is not moved
        self._project_was_empty = not self.project.mapLayers()

        # OsmAnd data are in WGS 84: use it as project CRS only for a new, empty project,
        # never change the CRS of a project the user already works in
        self.crs = QgsCoordinateReferenceSystem.fromEpsgId(4326)
        if not self.project.mapLayers() or not self.project.crs().isValid():
            self.project.setCrs(self.crs)

        # time used to name the gpkg, and the project if not already set
        now = datetime.now().strftime("%Y%m%d-%Hh%Mm%Ss")

        # The project is not saved: the import only adds layers, the user saves when he wants.

        self.osmand_root_path = self.dlg_import.QgsFW_osmand_root_path.filePath()
        self.dest_path = self.dlg_import.QgsFW_dest_path.filePath()
        self.dest_gpkg = f"{self.dest_path}/{now}_OsmAnd_bridge.gpkg"

        # Create dest directory if not exists
        os.makedirs(self.dest_path, exist_ok=True)

        # empty GeoPackage, to which the imported layers are added
        try:
            create_empty_geopackage(self.dest_gpkg)
        except RuntimeError as err:
            self.log(message=str(err), log_level=Qgis.Critical)
            self._push_error(
                self.tr("Issue when trying to create destination geopackage file ({self.dest_gpkg})").format(self=self)
            )
            return

        # copy (from the phone) and write the files in the background: QGIS stays usable
        self.import_task = OsmAndImportTask(
            self.tr("OsmAnd bridge import"),
            self._import_jobs(),
            self.dest_gpkg,
            self.dest_path,
            self.project.transformContext(),
            self.dlg_import.device_source,
            self._import_finished,
            skip_layers=() if self.dlg_import.cB_track_points.isChecked() else ("track_points",),
        )
        # the import runs in the background: if the user closes the project or opens another
        # one meanwhile, the import is cancelled and nothing is added to the new project
        self._project_changed = False
        self.project.cleared.connect(self._on_project_cleared)
        task_id = QgsApplication.taskManager().addTask(self.import_task)
        self._show_import_progress(task_id)

    def _on_project_cleared(self) -> None:
        """The project was closed, or replaced by another one, during the import."""
        self._project_changed = True
        if self.import_task is not None:
            self.import_task.cancel()

    def _disconnect_project(self) -> None:
        try:
            self.project.cleared.disconnect(self._on_project_cleared)
        except (TypeError, RuntimeError):  # not connected
            pass

    def _import_jobs(self) -> list:
        """Files to import, from the choices made in the import dialog."""
        root = self.osmand_root_path
        device_source = self.dlg_import.device_source
        jobs = []
        # GeoPackage layer name prefixes used by this import: two files must not share one
        used_prefixes = set()

        if self.dlg_import.cB_AVnotes.isChecked():
            jobs.append(
                ImportJob(
                    JOB_AVNOTES,
                    "avnotes",
                    f"{root}/avnotes",
                    from_device=device_source is not None,
                    # notes already in the project are not imported again
                    skip_names=frozenset(self.dlg_import.imported_avnotes),
                )
            )

        # favorites gpx files: one per favorites group (favorites.gpx, favorites-<group>.gpx...)
        if self.dlg_import.cB_favorites.isChecked():
            for favorites_file in find_favorites_files(root):
                prefix = unique_name(favorites_file.stem, used_prefixes)
                jobs.append(
                    ImportJob(GPX_KIND_FAVORITES, f"favorites/{favorites_file.name}", str(favorites_file), prefix)
                )

        if self.dlg_import.cB_itinerary.isChecked():
            prefix = unique_name("itinerary", used_prefixes)
            jobs.append(ImportJob(GPX_KIND_ITINERARY, "itinerary.gpx", f"{root}/itinerary.gpx", prefix))

        # selected gpx track files; the table shows their path relative to tracks/
        for item in self.dlg_import.tW_tracks.selectedItems():
            if item.column() != 0:
                continue
            relative_path = item.text()
            prefix = unique_name(track_layer_prefix(relative_path), used_prefixes)
            local_path = f"{root}/tracks/{relative_path}"
            jobs.append(
                ImportJob(
                    GPX_KIND_TRACK,
                    f"tracks/{relative_path}",
                    local_path,
                    prefix,
                    # a track already copied (to read its date) is not copied again
                    from_device=device_source is not None and not os.path.isfile(local_path),
                )
            )
        return jobs

    def _show_import_progress(self, task_id: int) -> None:
        """Progress bar and cancel button in the message bar, following the import task.

        The progress comes from QgsTaskManager.progressChanged, emitted in the main
        thread (QgsTask.progressChanged is emitted in the import thread).
        """
        message = self.iface.messageBar().createMessage(self.tr("Importing OsmAnd data..."))
        progress = QProgressBar()
        progress.setMaximum(100)
        try:  # Qt6 — enums namespaced
            progress.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        except AttributeError:  # Qt5
            progress.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        message.layout().addWidget(progress)
        cancel = QPushButton(self.tr("Cancel"))
        cancel.clicked.connect(self.import_task.cancel)
        message.layout().addWidget(cancel)
        self.iface.messageBar().pushWidget(message, Qgis.Info)

        def follow(changed_task_id, value) -> None:
            if changed_task_id == task_id:
                progress.setValue(int(value))

        self._progress_slot = follow
        QgsApplication.taskManager().progressChanged.connect(follow)

    def _import_finished(self, task) -> None:
        """Main thread: add the imported layers to the project, then end the import."""
        outcome = task.outcome
        self.import_task = None
        if self._progress_slot is not None:
            try:
                QgsApplication.taskManager().progressChanged.disconnect(self._progress_slot)
            except (TypeError, RuntimeError):
                pass
            self._progress_slot = None
        PlgLogger.clear_message_bar()
        self._disconnect_project()

        if self._project_changed:
            # never add the layers to (nor save) a project other than the one of the import
            self.log(
                message=self.tr(
                    "The project was closed or replaced during the import: the imported data were not "
                    "added to it. They are in {gpkg}."
                ).format(gpkg=self.dest_gpkg),
                log_level=Qgis.Warning,
                push=True,
                duration=0,
            )
            self.dlg_import.close()
            self.dlg_import.release_device_files()
            return

        warn_avnotes_without_location(outcome.avnotes_without_location)
        add_imported_layers(self, outcome.layers)

        # map background, only if the project has no OSM tile layer yet
        try:
            if not self._has_osm_background():
                socket.create_connection(("tile.openstreetmap.org", 443), timeout=5).close()
                tms = "type=xyz&url=https://tile.openstreetmap.org/{z}/{x}/{y}.png&zmax=19&zmin=0"
                layer = QgsRasterLayer(tms, "OpenStreetMap", "wms")
                QgsProject.instance().addMapLayer(layer)
                move_to_group(layer, self.tr("Map background"))
        except Exception:
            self.log(
                message=self.tr("No internet connection. Unable to load OSM tile background"),
                log_level=Qgis.Warning,
                push=True,
            )

        # zoom: automatic for a project that had no layers, offered for another one (the user may
        # be working elsewhere on the map: the import ran in the background)
        zoom = not self.extent.isEmpty()
        if zoom and self._project_was_empty:
            self.zoom_to_imported_data()
            zoom = False
        self.iface.mapCanvas().refresh()

        # final message
        if outcome.cancelled:
            self._push_final_message(
                self.tr("Import cancelled: {count} layer(s) imported.").format(count=len(outcome.layers)),
                Qgis.Warning,
                zoom,
            )
        elif outcome.failed:
            self._push_final_message(
                self.tr("{count} file(s) could not be imported, see the log for details: {files}").format(
                    count=len(outcome.failed), files=", ".join(outcome.failed)
                ),
                Qgis.Warning,
                zoom,
            )
        else:
            self._push_final_message("♪♫ This is the End, my only friend, the End ♫♪ ", Qgis.Success, zoom)

        # close dialog (its temporary copy of the phone files is removed)
        self.dlg_import.close()
        self.dlg_import.release_device_files()

    def zoom_to_imported_data(self) -> None:
        """Zoom the map on the data of the last import.

        The extent of the imported layers is in WGS 84 (OsmAnd data): it is reprojected
        into the CRS of the map, which may be another one (e.g. Lambert 93).
        """
        canvas = self.iface.mapCanvas()
        transform = QgsCoordinateTransform(self.crs, canvas.mapSettings().destinationCrs(), self.project)
        try:
            extent = transform.transformBoundingBox(QgsRectangle(self.extent))
        except QgsCsException:
            extent = QgsRectangle(self.extent)
        canvas.zoomToFeatureExtent(extent)
        canvas.refresh()

    def _push_final_message(self, text: str, level, zoom_button: bool) -> None:
        """Log the end of the import and show it in the message bar, with a zoom button if asked."""
        self.log(message=text, log_level=level)
        message = self.iface.messageBar().createMessage(self.plugin_name, text)
        if zoom_button:
            button = QPushButton(self.tr("Zoom to the imported data"))
            button.clicked.connect(self.zoom_to_imported_data)
            message.layout().addWidget(button)
        self.iface.messageBar().pushWidget(message, level, 0)
