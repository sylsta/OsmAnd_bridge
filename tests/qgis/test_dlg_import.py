#! python3  # noqa: E265

"""Import window filled from the test data, from a local folder or from a phone. Needs QGIS.

python -m pytest tests/qgis
"""

import shutil
import tempfile
import unittest
from pathlib import Path

from qgis.PyQt.QtWidgets import QDialogButtonBox
from qgis.testing import start_app

start_app()

from OsmAnd_bridge.core.device_source import DeviceSource, tracks_from_listing  # noqa: E402
from OsmAnd_bridge.gui.dlg_import import OsmAndBridgeImportDialog  # noqa: E402
from OsmAnd_bridge.toolbelt.preferences import PlgOptionsManager  # noqa: E402

DIR_OSMAND_FILES = Path(__file__).parents[1] / "fixtures" / "osmand_files"


def ok_enabled(dialog) -> bool:
    try:  # Qt6
        button = dialog.buttonBox.button(QDialogButtonBox.StandardButton.Ok)
    except AttributeError:  # Qt5
        button = dialog.buttonBox.button(QDialogButtonBox.Ok)
    return button.isEnabled()


class TestImportDialog(unittest.TestCase):
    def setUp(self):
        self.dialog = OsmAndBridgeImportDialog()
        self.dialog.rBdir.setChecked(True)
        self.dest = tempfile.TemporaryDirectory()

    def tearDown(self):
        PlgOptionsManager.set_value_from_key("import_track_points", True)
        PlgOptionsManager.set_value_from_key("last_osmand_folder", "")
        PlgOptionsManager.set_value_from_key("last_destination_folder", "")
        self.dialog.release_device_files()
        self.dialog.close()
        self.dialog.deleteLater()
        self.dest.cleanup()

    def open_folder(self, path: str) -> None:
        self.dialog.QgsFW_osmand_root_path.setFilePath(path)
        self.dialog.osmand_root_path_changed()  # in case setFilePath() does not emit fileChanged

    def table_rows(self) -> list:
        table = self.dialog.tW_tracks
        return [table.item(row, 0).text() for row in range(table.rowCount())]

    def selected_rows(self) -> list:
        table = self.dialog.tW_tracks
        return sorted(table.item(index.row(), 0).text() for index in table.selectionModel().selectedRows())

    def test_initial_state(self):
        self.assertFalse(ok_enabled(self.dialog))
        # QGIS icons, the same on every system
        self.assertFalse(self.dialog.selectAllTracksPB.icon().isNull())
        self.assertFalse(self.dialog.clearPB.icon().isNull())
        for check_box in (self.dialog.cB_favorites, self.dialog.cB_itinerary, self.dialog.cB_AVnotes):
            self.assertFalse(check_box.isEnabled())

    def test_local_folder(self):
        self.open_folder(str(DIR_OSMAND_FILES))
        self.assertEqual(len(self.table_rows()), 6)
        self.assertIn("Hiking/Pic_Saint-Loup.gpx", self.table_rows())
        # only the recorded tracks are selected
        self.assertEqual(self.selected_rows(), sorted(r for r in self.table_rows() if r.startswith("rec/")))
        for check_box in (self.dialog.cB_favorites, self.dialog.cB_itinerary, self.dialog.cB_AVnotes):
            self.assertTrue(check_box.isEnabled() and check_box.isChecked(), check_box.objectName())

        # OK needs a destination folder
        self.assertFalse(ok_enabled(self.dialog))
        self.dialog.QgsFW_dest_path.setFilePath(self.dest.name)
        self.dialog.destination_changed()
        self.assertTrue(ok_enabled(self.dialog))

        # nothing selected or ticked: OK disabled again
        self.dialog.clear_tracks_selection()
        for check_box in (self.dialog.cB_favorites, self.dialog.cB_itinerary, self.dialog.cB_AVnotes):
            check_box.setChecked(False)
        self.assertFalse(ok_enabled(self.dialog))
        self.dialog.select_all_tracks()
        self.assertEqual(len(self.selected_rows()), 6)
        self.assertTrue(ok_enabled(self.dialog))

    def test_selection_buttons(self):
        """ "Select all" greyed out when all tracks are selected, "Clear selection" when none is."""
        select_all, clear = self.dialog.selectAllTracksPB, self.dialog.clearPB
        self.assertFalse(select_all.isEnabled() or clear.isEnabled())  # empty table
        self.open_folder(str(DIR_OSMAND_FILES))
        self.assertTrue(select_all.isEnabled() and clear.isEnabled())  # 4 of the 6 tracks selected
        self.dialog.select_all_tracks()
        self.assertFalse(select_all.isEnabled())
        self.assertTrue(clear.isEnabled())
        self.dialog.clear_tracks_selection()
        self.assertTrue(select_all.isEnabled())
        self.assertFalse(clear.isEnabled())
        # a click on one cell selects its whole row
        self.dialog.tW_tracks.selectRow(0)
        self.assertEqual(len(self.dialog.tW_tracks.selectionModel().selectedRows()), 1)
        self.assertTrue(select_all.isEnabled() and clear.isEnabled())

    def test_track_points_check_box(self):
        """Ticked by default, enabled with the tracks table, remembered from one import to the next."""
        check_box = self.dialog.cB_track_points
        self.assertTrue(check_box.isChecked())
        self.assertFalse(check_box.isEnabled())  # no track listed yet
        self.open_folder(str(DIR_OSMAND_FILES))
        self.assertTrue(check_box.isEnabled())
        check_box.setChecked(False)
        self.assertFalse(PlgOptionsManager.get_value_from_key("import_track_points", True, exp_type=bool))
        other = OsmAndBridgeImportDialog()
        self.assertFalse(other.cB_track_points.isChecked())
        other.deleteLater()
        with tempfile.TemporaryDirectory() as empty:
            self.open_folder(empty)
        self.assertFalse(check_box.isEnabled())

    def test_already_imported(self):
        """A track already in the project is greyed out, with a tooltip, and not selected by default."""
        from qgis.core import QgsProject, QgsVectorLayer

        from OsmAnd_bridge.core.tracks import SOURCE_PROPERTY

        layer = QgsVectorLayer("LineString?crs=EPSG:4326", "renamed by the user", "memory")
        layer.setCustomProperty(SOURCE_PROPERTY, "tracks/rec/2024-03-14_15-36_Thu.gpx")
        QgsProject.instance().addMapLayer(layer)
        try:
            self.open_folder(str(DIR_OSMAND_FILES))
            self.assertEqual(self.dialog.imported_tracks, {"rec/2024-03-14_15-36_Thu.gpx"})
            self.assertEqual(
                self.selected_rows(),
                sorted(r for r in self.table_rows() if r.startswith("rec/") and r != "rec/2024-03-14_15-36_Thu.gpx"),
            )
            table = self.dialog.tW_tracks
            for row in range(table.rowCount()):
                imported = table.item(row, 0).text() == "rec/2024-03-14_15-36_Thu.gpx"
                self.assertEqual(bool(table.item(row, 0).toolTip()), imported)
                self.assertEqual(bool(table.item(row, 2).toolTip()), imported)
            # it can still be selected by hand
            self.dialog.select_all_tracks()
            self.assertIn("rec/2024-03-14_15-36_Thu.gpx", self.selected_rows())
        finally:
            QgsProject.instance().removeAllMapLayers()

    def test_favorites_itinerary_avnotes_already_imported(self):
        """Unchanged favorites: unticked; changed itinerary: ticked; only the new AV notes imported."""
        from qgis.core import QgsFeature, QgsProject, QgsVectorLayer

        from OsmAnd_bridge.core.already_imported import SOURCE_SHA1_PROPERTY, file_sha1
        from OsmAnd_bridge.core.tracks import SOURCE_PROPERTY

        project = QgsProject.instance()
        for name in ("favorites.gpx", "favorites-Restaurants.gpx"):
            layer = QgsVectorLayer("Point?crs=EPSG:4326", name, "memory")
            layer.setCustomProperty(SOURCE_PROPERTY, f"favorites/{name}")
            layer.setCustomProperty(SOURCE_SHA1_PROPERTY, file_sha1(str(DIR_OSMAND_FILES / "favorites" / name)))
            project.addMapLayer(layer)
        itinerary = QgsVectorLayer("Point?crs=EPSG:4326", "itinerary", "memory")
        itinerary.setCustomProperty(SOURCE_PROPERTY, "itinerary.gpx")
        itinerary.setCustomProperty(SOURCE_SHA1_PROPERTY, "rewritten since")
        project.addMapLayer(itinerary)
        notes = QgsVectorLayer("Point?crs=EPSG:4326&field=filename:string", "Picture notes", "memory")
        notes.setCustomProperty(SOURCE_PROPERTY, "avnotes")
        feature = QgsFeature(notes.fields())
        feature.setAttribute("filename", "xVygQgkE--.1.jpg")
        notes.dataProvider().addFeatures([feature])
        project.addMapLayer(notes)
        try:
            self.open_folder(str(DIR_OSMAND_FILES))
            self.assertTrue(self.dialog.cB_favorites.isEnabled())
            self.assertFalse(self.dialog.cB_favorites.isChecked())
            self.assertTrue(self.dialog.cB_favorites.toolTip())
            self.assertTrue(self.dialog.cB_itinerary.isChecked())
            self.assertEqual(self.dialog.cB_itinerary.toolTip(), "")
            self.assertTrue(self.dialog.cB_AVnotes.isChecked())  # 4 new notes
            self.assertEqual(self.dialog.imported_avnotes, {"xVygQgkE--.1.jpg"})
            self.assertIn("4", self.dialog.cB_AVnotes.toolTip())
        finally:
            project.removeAllMapLayers()

    def test_start_folders(self):
        """The folder choosers open in the last folder chosen in the plugin, never in a deleted one."""
        import os

        home = os.path.expanduser("~")
        # a folder chosen once, deleted since (e.g. a test destination "fe")
        PlgOptionsManager.set_value_from_key("last_destination_folder", str(Path(self.dest.name) / "fe"))
        dialog = OsmAndBridgeImportDialog()
        self.assertEqual(dialog.QgsFW_dest_path.defaultRoot(), home)
        self.assertEqual(dialog.QgsFW_osmand_root_path.defaultRoot(), home)
        dialog.deleteLater()

        # choosing folders: remembered for the next import
        self.dialog.QgsFW_dest_path.setFilePath(self.dest.name)
        self.dialog.destination_changed()
        self.open_folder(str(DIR_OSMAND_FILES))
        self.assertEqual(self.dialog.QgsFW_dest_path.defaultRoot(), self.dest.name)
        other = OsmAndBridgeImportDialog()
        self.assertEqual(other.QgsFW_dest_path.defaultRoot(), self.dest.name)
        self.assertEqual(Path(other.QgsFW_osmand_root_path.defaultRoot()), DIR_OSMAND_FILES)
        other.deleteLater()

    def test_folder_choosers_show_folders_only(self):
        """ShowDirsOnly: under KDE, the real folder chooser (with "New folder") is used."""
        from qgis.PyQt.QtWidgets import QFileDialog

        try:  # Qt6
            show_dirs_only = QFileDialog.Option.ShowDirsOnly
        except AttributeError:  # Qt5
            show_dirs_only = QFileDialog.ShowDirsOnly
        for widget in (self.dialog.QgsFW_osmand_root_path, self.dialog.QgsFW_dest_path):
            self.assertTrue(widget.options() & show_dirs_only, widget.objectName())

    def test_folder_without_data(self):
        with tempfile.TemporaryDirectory() as empty:
            self.open_folder(empty)
        self.assertEqual(self.table_rows(), [])
        for check_box in (self.dialog.cB_favorites, self.dialog.cB_itinerary, self.dialog.cB_AVnotes):
            self.assertFalse(check_box.isEnabled())

    def test_phone(self):
        """On a phone, tracks and AV notes come from the listing: they are not copied."""
        local_root = tempfile.mkdtemp()
        shutil.copytree(DIR_OSMAND_FILES / "favorites", Path(local_root, "favorites"))
        self.dialog.device_source = DeviceSource(
            device="Phone",
            root="Internal storage/Android/media/net.osmand.plus/files",
            local_root=local_root,
            tracks=tracks_from_listing(
                [("rec/2026-12/2026-12-05_16-55_Sat.gpx", None, None), ("Bike/col.gpx", 2048, 1_764_950_100.0)]
            ),
            avnotes=["Photo_2026-12-05_16-55-00_xVygQgkE--.jpg", "notes.txt"],
        )
        self.open_folder(local_root)
        self.assertIsNotNone(self.dialog.device_source)
        self.assertEqual(sorted(self.table_rows()), ["Bike/col.gpx", "rec/2026-12/2026-12-05_16-55_Sat.gpx"])
        self.assertEqual(self.selected_rows(), ["rec/2026-12/2026-12-05_16-55_Sat.gpx"])
        # unknown size and date are left empty
        table = self.dialog.tW_tracks
        rows = {table.item(row, 0).text(): row for row in range(table.rowCount())}
        self.assertEqual(table.item(rows["rec/2026-12/2026-12-05_16-55_Sat.gpx"], 1).text(), "")
        self.assertEqual(table.item(rows["Bike/col.gpx"], 1).text(), "2 KB")
        self.assertTrue(self.dialog.cB_AVnotes.isEnabled())
        self.assertTrue(self.dialog.cB_favorites.isEnabled())
        self.assertFalse(self.dialog.cB_itinerary.isEnabled())  # not copied in this test

        # choosing another folder forgets the phone
        self.open_folder(str(DIR_OSMAND_FILES))
        self.assertIsNone(self.dialog.device_source)
        self.assertEqual(len(self.table_rows()), 6)
        shutil.rmtree(local_root, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
