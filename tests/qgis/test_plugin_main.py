#! python3  # noqa: E265

"""End of an import in the project: project change, zoom, no save. Needs QGIS.

python -m pytest tests/qgis
"""

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from qgis.core import QgsCoordinateReferenceSystem, QgsProject, QgsRectangle
from qgis.testing import start_app

start_app()

from OsmAnd_bridge.core.geopackage import create_empty_geopackage  # noqa: E402
from OsmAnd_bridge.core.import_process import GPX_KIND_TRACK  # noqa: E402
from OsmAnd_bridge.core.import_task import ImportJob, OsmAndImportTask  # noqa: E402
from OsmAnd_bridge.plugin_main import OsmAndBridge  # noqa: E402
from OsmAnd_bridge.toolbelt.qgis_compat import null_rectangle  # noqa: E402

DIR_OSMAND_FILES = Path(__file__).parents[1] / "fixtures" / "osmand_files"
RECORDED = "tracks/rec/2024-03-14_15-36_Thu.gpx"


class TestEndOfImport(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.iface = mock.MagicMock()
        # the simulated map needs a real CRS: QgsCoordinateTransform refuses a MagicMock
        self.iface.mapCanvas().mapSettings().destinationCrs.return_value = QgsCoordinateReferenceSystem("EPSG:4326")
        self.plugin = OsmAndBridge(self.iface)
        self.plugin.crs = QgsCoordinateReferenceSystem("EPSG:4326")
        self.plugin.extent = null_rectangle()
        self.plugin.dest_gpkg = str(Path(self.tmp_dir.name) / "import.gpkg")
        self.plugin.dest_path = self.tmp_dir.name
        self.plugin.dlg_import = mock.MagicMock()
        create_empty_geopackage(self.plugin.dest_gpkg)

    def tearDown(self):
        self.plugin._disconnect_project()
        QgsProject.instance().clear()
        self.tmp_dir.cleanup()

    def run_task(self):
        task = OsmAndImportTask(
            "test",
            [ImportJob(GPX_KIND_TRACK, RECORDED, str(DIR_OSMAND_FILES / RECORDED), "rec")],
            self.plugin.dest_gpkg,
            self.plugin.dest_path,
            QgsProject.instance().transformContext(),
        )
        task.run()
        return task

    def test_project_replaced_during_import(self):
        """Closing or replacing the project cancels the import; nothing is added to the new project."""
        self.plugin.import_task = mock.MagicMock()
        self.plugin._project_changed = False
        QgsProject.instance().cleared.connect(self.plugin._on_project_cleared)
        QgsProject.instance().clear()  # what opening another project does
        self.assertTrue(self.plugin._project_changed)
        self.plugin.import_task.cancel.assert_called_once()

        task = self.run_task()
        self.plugin._import_finished(task)
        self.assertEqual(len(QgsProject.instance().mapLayers()), 0)
        self.plugin.dlg_import.close.assert_called_once()
        self.assertEqual(QgsProject.instance().fileName(), "")  # nothing saved

    def test_layers_added_without_saving(self):
        self.plugin._project_changed = False
        self.plugin._project_was_empty = True
        with mock.patch.object(self.plugin, "_has_osm_background", return_value=True):
            self.plugin._import_finished(self.run_task())
        self.assertGreater(len(QgsProject.instance().mapLayers()), 0)
        self.assertEqual(QgsProject.instance().fileName(), "")  # the project is not saved
        self.iface.mapCanvas().zoomToFeatureExtent.assert_called_once()  # empty project: zoomed

    def test_existing_project_not_moved(self):
        """A project that already had layers is not zoomed: a button offers it."""
        self.plugin._project_changed = False
        self.plugin._project_was_empty = False
        with mock.patch.object(self.plugin, "_has_osm_background", return_value=True):
            self.plugin._import_finished(self.run_task())
        self.iface.mapCanvas().zoomToFeatureExtent.assert_not_called()
        self.iface.messageBar().pushWidget.assert_called()

    def test_zoom_in_project_crs(self):
        """The WGS 84 extent of the imported data is reprojected into the CRS of the map."""
        self.plugin.extent = QgsRectangle(3.6, 43.39, 3.70, 43.41)  # near Sète
        self.iface.mapCanvas().mapSettings().destinationCrs.return_value = QgsCoordinateReferenceSystem("EPSG:2154")
        self.plugin.zoom_to_imported_data()
        extent = self.iface.mapCanvas().zoomToFeatureExtent.call_args[0][0]
        # Lambert 93 coordinates (metres), not degrees
        self.assertGreater(extent.xMinimum(), 700000)
        self.assertGreater(extent.yMinimum(), 6000000)


if __name__ == "__main__":
    unittest.main()
