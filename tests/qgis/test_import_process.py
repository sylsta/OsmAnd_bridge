#! python3  # noqa: E265

"""Import of the OsmAnd test data set into a GeoPackage. Needs QGIS.

Usage from the repo root folder (inside a QGIS Python environment, e.g. the
qgis/qgis Docker image used in CI):

    python -m pytest tests/qgis
"""

import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from osgeo import gdal
from qgis.core import (
    QgsExpression,
    QgsExpressionContext,
    QgsFeature,
    QgsFields,
    QgsProject,
    QgsVectorLayer,
)
from qgis.testing import start_app

start_app()

from OsmAnd_bridge.core.geopackage import create_empty_geopackage  # noqa: E402
from OsmAnd_bridge.core.import_process import (  # noqa: E402
    AVNOTE_PATH_EXPRESSION,
    GPX_KIND_TRACK,
    PHOTO_URL_EXPRESSION,
    get_or_create_group,
    import_avnotes,
    import_gpx_track_file,
)
from OsmAnd_bridge.toolbelt.qgis_compat import new_field, null_rectangle  # noqa: E402

DIR_OSMAND_FILES = Path(__file__).parents[1] / "fixtures" / "osmand_files"


class FakePlugin:
    """Bare minimum of the OsmAndBridge attributes used by the import functions."""

    def __init__(self, dest_gpkg: str):
        self.dest_gpkg = dest_gpkg
        self.extent = null_rectangle()

    @staticmethod
    def tr(message: str) -> str:
        return message


class TestImportGpx(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.dest_gpkg = str(Path(self.tmp_dir.name) / "test_OsmAnd_bridge.gpkg")
        create_empty_geopackage(self.dest_gpkg)
        self.plugin = FakePlugin(self.dest_gpkg)

    def tearDown(self):
        QgsProject.instance().clear()
        self.tmp_dir.cleanup()

    def test_import_track(self):
        """A recorded track ends up in the GeoPackage and in a 'Tracks' group."""
        gpx = DIR_OSMAND_FILES / "tracks" / "rec" / "2024-03-14_15-36_Thu.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))

        layer = QgsVectorLayer(f"{self.dest_gpkg}|layername={gpx.stem}_tracks", "track", "ogr")
        self.assertTrue(layer.isValid())
        self.assertGreater(layer.featureCount(), 0)
        self.assertFalse(self.plugin.extent.isEmpty())

        group = QgsProject.instance().layerTreeRoot().findGroup("Tracks")
        self.assertIsNotNone(group)

    def test_import_favorites(self):
        """Favorites go to the 'Favorites' group."""
        gpx = DIR_OSMAND_FILES / "favorites" / "favorites.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))
        self.assertIsNotNone(QgsProject.instance().layerTreeRoot().findGroup("Favorites"))

    def test_import_favorites_group(self):
        """A favorites group file (favorites-<group>.gpx) also goes to the 'Favorites' group."""
        gpx = DIR_OSMAND_FILES / "favorites" / "favorites-Restaurants.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))

        layer = QgsVectorLayer(f"{self.dest_gpkg}|layername=favorites-Restaurants_waypoints", "fav", "ogr")
        self.assertTrue(layer.isValid())
        self.assertEqual(layer.featureCount(), 2)

        group = QgsProject.instance().layerTreeRoot().findGroup("Favorites")
        self.assertIsNotNone(group)
        self.assertIsNone(QgsProject.instance().layerTreeRoot().findGroup("Waypoints"))

    def test_osmand_extensions_kept(self):
        """OsmAnd <extensions> become osmand_* fields, even when they only appear late in the file."""
        # the first osmand:speed of this track is on its 89th point
        gpx = DIR_OSMAND_FILES / "tracks" / "rec" / "2024-03-14_15-36_Thu.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))
        layer = QgsVectorLayer(f"{self.dest_gpkg}|layername={gpx.stem}_track_points", "points", "ogr")
        self.assertTrue(layer.isValid())
        index = layer.fields().indexOf("osmand_speed")
        self.assertGreaterEqual(index, 0)
        values = [f[index] for f in layer.getFeatures() if f[index] not in (None, "")]
        # every speed of the file is read, not only those after the start
        self.assertEqual(len(values), gpx.read_bytes().count(b"<osmand:speed>"))
        self.assertAlmostEqual(float(values[-1]), 3.5)

        # the original file is left untouched (a modified copy is read)
        self.assertNotIn(b"xmlns:ogr", gpx.read_bytes())

        favorites = DIR_OSMAND_FILES / "favorites" / "favorites.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(favorites)))
        layer = QgsVectorLayer(f"{self.dest_gpkg}|layername=favorites_waypoints", "fav", "ogr")
        for field in ("osmand_color", "osmand_icon", "osmand_background"):
            self.assertGreaterEqual(layer.fields().indexOf(field), 0, field)

    def test_gdal_option_restored(self):
        """GPX_USE_EXTENSIONS is only set while reading: the user's GDAL settings are left alone."""
        gdal.SetConfigOption("GPX_USE_EXTENSIONS", None)
        gpx = DIR_OSMAND_FILES / "tracks" / "rec" / "2024-03-14_15-36_Thu.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))
        self.assertIsNone(gdal.GetConfigOption("GPX_USE_EXTENSIONS"))

    def test_import_other_track(self):
        """A track outside tracks/rec/ (planned route, imported track) is a track too."""
        gpx = DIR_OSMAND_FILES / "tracks" / "Hiking" / "Pic_Saint-Loup.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx), "Hiking_Pic_Saint-Loup", GPX_KIND_TRACK))
        layer = QgsVectorLayer(f"{self.dest_gpkg}|layername=Hiking_Pic_Saint-Loup_tracks", "track", "ogr")
        self.assertTrue(layer.isValid())
        self.assertEqual(layer.featureCount(), 1)
        self.assertGreaterEqual(layer.fields().indexOf("osmand_color"), 0)
        root = QgsProject.instance().layerTreeRoot()
        self.assertIsNotNone(root.findGroup("Tracks"))
        self.assertIsNotNone(root.findGroup("Waypoints"))

    def test_track_named_like_favorites(self):
        """tracks/favorites.gpx is a track: it must not go to the Favorites group."""
        gpx = Path(self.tmp_dir.name) / "favorites.gpx"
        shutil.copy(DIR_OSMAND_FILES / "tracks" / "Hiking" / "Pic_Saint-Loup.gpx", gpx)
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx), "favorites", GPX_KIND_TRACK))
        root = QgsProject.instance().layerTreeRoot()
        self.assertIsNotNone(root.findGroup("Tracks"))
        self.assertIsNone(root.findGroup("Favorites"))

    def test_missing_file(self):
        """A missing file imports nothing and does not raise."""
        result = import_gpx_track_file(self.plugin, str(DIR_OSMAND_FILES / "does_not_exist.gpx"))
        self.assertTrue(result)
        self.assertEqual(len(QgsProject.instance().mapLayers()), 0)


class TestGroups(unittest.TestCase):
    """Existing layer tree groups are reused, never created twice."""

    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.dest_gpkg = str(Path(self.tmp_dir.name) / "test_OsmAnd_bridge.gpkg")
        create_empty_geopackage(self.dest_gpkg)
        self.plugin = FakePlugin(self.dest_gpkg)
        self.root = QgsProject.instance().layerTreeRoot()

    def tearDown(self):
        QgsProject.instance().clear()
        self.tmp_dir.cleanup()

    def groups_named(self, name):
        return [g for g in self.root.findGroups(True) if g.name() == name]

    def test_import_twice(self):
        """Importing again (e.g. a second import into the same project) reuses the groups."""
        tracks = sorted((DIR_OSMAND_FILES / "tracks" / "rec").glob("*.gpx"))[:2]
        for gpx in tracks + tracks:
            self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))
        self.assertEqual(len(self.groups_named("Tracks")), 1)

    def test_existing_empty_group(self):
        """An existing empty group is reused (an empty node has length 0 under QGIS 4)."""
        empty = self.root.addGroup("Tracks")
        self.assertIs(get_or_create_group("Tracks"), empty)
        gpx = DIR_OSMAND_FILES / "tracks" / "rec" / "2024-03-14_15-36_Thu.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))
        self.assertEqual(len(self.groups_named("Tracks")), 1)
        self.assertGreater(len(empty.children()), 0)

    def test_existing_nested_group(self):
        """A group the user moved inside another group is reused where it is."""
        parent = self.root.addGroup("OsmAnd")
        nested = parent.addGroup("Favorites")
        gpx = DIR_OSMAND_FILES / "favorites" / "favorites.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))
        self.assertEqual(len(self.groups_named("Favorites")), 1)
        self.assertGreater(len(nested.children()), 0)

    def test_legacy_favorites_group_renamed(self):
        """A 'favorites' group made by an older version of the plugin becomes 'Favorites'."""
        legacy = self.root.addGroup("favorites")
        gpx = DIR_OSMAND_FILES / "favorites" / "favorites.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))
        self.assertEqual(legacy.name(), "Favorites")
        self.assertEqual(self.groups_named("favorites"), [])
        self.assertEqual(len(self.groups_named("Favorites")), 1)


class TestImportAvNotes(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        dest = Path(self.tmp_dir.name)
        (dest / "avnotes").mkdir()
        self.dest_gpkg = str(dest / "test_OsmAnd_bridge.gpkg")
        create_empty_geopackage(self.dest_gpkg)

        self.plugin = FakePlugin(self.dest_gpkg)
        self.plugin.dlg_import = SimpleNamespace(
            QgsFW_osmand_root_path=SimpleNamespace(filePath=lambda: str(DIR_OSMAND_FILES)),
            QgsFW_dest_path=SimpleNamespace(filePath=lambda: str(dest)),
        )
        self.plugin.iface = mock.MagicMock()

    def tearDown(self):
        QgsProject.instance().clear()
        self.tmp_dir.cleanup()

    def test_import(self):
        """Old and new file names are located; the note without location is skipped."""
        import_avnotes(self.plugin, str(DIR_OSMAND_FILES / "avnotes"))

        audio = QgsVectorLayer(f"{self.dest_gpkg}|layername=audio", "audio", "ogr")
        picture = QgsVectorLayer(f"{self.dest_gpkg}|layername=picture", "picture", "ogr")
        video = QgsVectorLayer(f"{self.dest_gpkg}|layername=video", "video", "ogr")
        self.assertEqual(audio.featureCount(), 2)  # Audio_..._12-15-00.3gp has no location
        self.assertEqual(picture.featureCount(), 2)
        self.assertEqual(video.featureCount(), 1)

        features = {f["filename"]: f for f in picture.getFeatures()}
        renamed = features["Mon rond-point Photo_2026-11-28_12-12-00_xVygQgkE--_2.jpg"]
        self.assertEqual(renamed["description"], "Mon rond-point")
        self.assertEqual(renamed["date"], "2026-11-28 12:12:00")
        self.assertAlmostEqual(renamed.geometry().asPoint().y(), 43.61592, places=4)
        self.assertAlmostEqual(renamed.geometry().asPoint().x(), 3.87337, places=4)

        copied = sorted(p.name for p in Path(self.tmp_dir.name, "avnotes").iterdir())
        self.assertNotIn("Audio_2026-11-28_12-15-00.3gp", copied)
        self.assertEqual(len(copied), 5)

    def test_note_path_follows_the_geopackage(self):
        """Map tips and actions find the note next to the GeoPackage, even after moving the folder."""
        import shutil

        from qgis.core import QgsExpressionContextUtils

        import_avnotes(self.plugin, str(DIR_OSMAND_FILES / "avnotes"))
        moved = Path(self.tmp_dir.name, "moved")
        moved.mkdir()
        shutil.copy(self.dest_gpkg, moved / "copy.gpkg")
        shutil.copytree(Path(self.tmp_dir.name, "avnotes"), moved / "avnotes")

        layer = QgsVectorLayer(f"{moved / 'copy.gpkg'}|layername=picture", "picture", "ogr")
        feature = next(layer.getFeatures())
        context = QgsExpressionContext()
        context.appendScope(QgsExpressionContextUtils.layerScope(layer))
        context.setFeature(feature)
        expression = QgsExpression(AVNOTE_PATH_EXPRESSION)
        path = expression.evaluate(context)
        self.assertFalse(expression.hasEvalError(), expression.evalErrorString())
        self.assertEqual(Path(path), moved / "avnotes" / feature["filename"])
        self.assertNotEqual(Path(feature["full_path"]).parent.parent, moved)  # full_path is the old place


class TestPhotoMapTip(unittest.TestCase):
    """The photo map tip needs a valid file URL on every platform."""

    def url(self, full_path: str) -> str:
        fields = QgsFields()
        fields.append(new_field("full_path", "string"))
        fields.append(new_field("relative_path", "string"))
        feature = QgsFeature(fields)
        feature.setAttribute("full_path", full_path)  # no layer in this context: full_path is used
        context = QgsExpressionContext()
        context.setFields(fields)
        context.setFeature(feature)
        expression = QgsExpression(PHOTO_URL_EXPRESSION)
        value = expression.evaluate(context)
        self.assertFalse(expression.hasEvalError(), expression.evalErrorString())
        return value

    def test_linux(self):
        self.assertEqual(
            self.url("/home/me/OsmAnd/avnotes/Mon rond-point Photo_2026.jpg"),
            "file:///home/me/OsmAnd/avnotes/Mon%20rond-point%20Photo_2026.jpg",
        )

    def test_windows(self):
        self.assertEqual(
            self.url("C:/Users/me/avnotes/xVygQgkE--.1.jpg"), "file:///C:/Users/me/avnotes/xVygQgkE--.1.jpg"
        )
        self.assertEqual(self.url("C:\\Users\\me\\a b.jpg"), "file:///C:/Users/me/a%20b.jpg")

    def test_special_characters(self):
        self.assertEqual(self.url("/tmp/50%#1.jpg"), "file:///tmp/50%25%231.jpg")


if __name__ == "__main__":
    unittest.main()
