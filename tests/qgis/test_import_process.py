#! python3  # noqa: E265

"""Import of the OsmAnd test data set into a GeoPackage. Needs QGIS.

Usage from the repo root folder (inside a QGIS Python environment, e.g. the
qgis/qgis Docker image used in CI):

    python -m pytest tests/qgis
"""

import tempfile
import unittest
from pathlib import Path

from qgis.core import QgsField, QgsFields, QgsProject, QgsRectangle, QgsVectorLayer, QgsWkbTypes
from qgis.PyQt.QtCore import QVariant
from qgis.testing import start_app

start_app()

from OsmAnd_bridge.core.geopackage import create_empty_gpkg_layer  # noqa: E402
from OsmAnd_bridge.core.import_process import import_gpx_track_file  # noqa: E402

DIR_OSMAND_FILES = Path(__file__).parents[1] / "fixtures" / "osmand_files"


class FakePlugin:
    """Bare minimum of the OsmAndBridge attributes used by the import functions."""

    def __init__(self, dest_gpkg: str):
        self.dest_gpkg = dest_gpkg
        self.extent = QgsRectangle()
        self.extent.setMinimal()

    @staticmethod
    def tr(message: str) -> str:
        return message


class TestImportGpx(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.dest_gpkg = str(Path(self.tmp_dir.name) / "test_OsmAnd_bridge.gpkg")
        schema = QgsFields()
        schema.append(QgsField("bool_field", QVariant.Bool))
        create_empty_gpkg_layer(self.dest_gpkg, "temp_table", QgsWkbTypes.NoGeometry, "", schema)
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
        """Favorites go to the 'favorites' group."""
        gpx = DIR_OSMAND_FILES / "favorites" / "favorites.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))
        self.assertIsNotNone(QgsProject.instance().layerTreeRoot().findGroup("favorites"))

    def test_import_favorites_group(self):
        """A favorites group file (favorites-<group>.gpx) also goes to the 'favorites' group."""
        gpx = DIR_OSMAND_FILES / "favorites" / "favorites-Restaurants.gpx"
        self.assertTrue(import_gpx_track_file(self.plugin, str(gpx)))

        layer = QgsVectorLayer(f"{self.dest_gpkg}|layername=favorites-Restaurants_waypoints", "fav", "ogr")
        self.assertTrue(layer.isValid())
        self.assertEqual(layer.featureCount(), 2)

        group = QgsProject.instance().layerTreeRoot().findGroup("favorites")
        self.assertIsNotNone(group)
        self.assertIsNone(QgsProject.instance().layerTreeRoot().findGroup("Waypoints"))

    def test_missing_file(self):
        """A missing file imports nothing and does not raise."""
        result = import_gpx_track_file(self.plugin, str(DIR_OSMAND_FILES / "does_not_exist.gpx"))
        self.assertTrue(result)
        self.assertEqual(len(QgsProject.instance().mapLayers()), 0)


if __name__ == "__main__":
    unittest.main()
