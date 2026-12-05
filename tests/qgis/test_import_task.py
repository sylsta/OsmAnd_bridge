#! python3  # noqa: E265

"""Background import (QgsTask), OsmAnd colours and QGIS compatibility helpers. Needs QGIS.

python -m pytest tests/qgis
"""

import shutil
import tempfile
import unittest
from pathlib import Path

from qgis.core import QgsExpression, QgsExpressionContext, QgsFeature, QgsFields, QgsProject, QgsVectorLayer
from qgis.testing import start_app

start_app()

from OsmAnd_bridge.core.device_source import DeviceSource, tracks_from_listing  # noqa: E402
from OsmAnd_bridge.core.geopackage import create_empty_geopackage  # noqa: E402
from OsmAnd_bridge.core.import_process import (  # noqa: E402
    GPX_KIND_FAVORITES,
    GPX_KIND_ITINERARY,
    GPX_KIND_TRACK,
    add_imported_layers,
    apply_osmand_colors,
)
from OsmAnd_bridge.core.import_task import JOB_AVNOTES, ImportJob, OsmAndImportTask  # noqa: E402
from OsmAnd_bridge.core.osmand_style import osmand_color_expression, osmand_width_expression  # noqa: E402
from OsmAnd_bridge.toolbelt.qgis_compat import (  # noqa: E402
    new_field,
    null_rectangle,
    symbol_layer_property,
)

DIR_OSMAND_FILES = Path(__file__).parents[1] / "fixtures" / "osmand_files"
RECORDED = "tracks/rec/2024-03-14_15-36_Thu.gpx"
HIKING = "tracks/Hiking/Pic_Saint-Loup.gpx"
BIKE = "tracks/Bike/Col_du_Vent.gpx"


class Destination:
    """Destination folder and GeoPackage, as prepared by OsmAndBridge.run()."""

    def __init__(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.dest_dir = self.tmp_dir.name
        self.dest_gpkg = str(Path(self.dest_dir) / "test_OsmAnd_bridge.gpkg")
        create_empty_geopackage(self.dest_gpkg)
        self.extent = null_rectangle()

    def cleanup(self):
        QgsProject.instance().clear()
        self.tmp_dir.cleanup()


def evaluate(expression_text: str, field_value, field_name: str = "osmand_color"):
    fields = QgsFields()
    fields.append(new_field(field_name, "string"))
    feature = QgsFeature(fields)
    feature.setAttribute(field_name, field_value)
    context = QgsExpressionContext()
    context.setFields(fields)
    context.setFeature(feature)
    expression = QgsExpression(expression_text)
    value = expression.evaluate(context)
    assert not expression.hasEvalError(), expression.evalErrorString()
    return value


class TestCompat(unittest.TestCase):
    def test_null_rectangle(self):
        rectangle = null_rectangle()
        self.assertTrue(rectangle.isEmpty())

    def test_fields(self):
        for field_type in ("string", "double", "int", "bool"):
            field = new_field("f", field_type)
            self.assertEqual(field.name(), "f")
        # typeName() is the provider type name, empty for a field created here: check the type itself
        self.assertFalse(new_field("s", "string").isNumeric())
        self.assertTrue(new_field("d", "double").isNumeric())
        self.assertTrue(new_field("i", "int").isNumeric())
        self.assertFalse(new_field("b", "bool").isNumeric())

    def test_symbol_property(self):
        self.assertIsNotNone(symbol_layer_property("FillColor"))
        self.assertIsNotNone(symbol_layer_property("StrokeColor"))


class TestGeoPackage(unittest.TestCase):
    def test_create_empty(self):
        """An empty GeoPackage without any table; an existing file is kept."""
        from osgeo import ogr

        with tempfile.TemporaryDirectory() as tmp:
            path = str(Path(tmp) / "a.gpkg")
            create_empty_geopackage(path)
            # opened in update mode, as QgsVectorFileWriter does to add layers (GDAL may refuse
            # to open a GeoPackage without any table in read-only mode)
            dataset = ogr.Open(path, 1)
            self.assertIsNotNone(dataset)
            self.assertEqual(dataset.GetLayerCount(), 0)
            self.assertIsNotNone(dataset.CreateLayer("added", geom_type=ogr.wkbPoint))
            dataset = None
            self.assertEqual(ogr.Open(path).GetLayerCount(), 1)
            Path(path).touch()
            size = Path(path).stat().st_size
            create_empty_geopackage(path)
            self.assertEqual(Path(path).stat().st_size, size)


class TestGeoPackageErrors(unittest.TestCase):
    def test_error_with_and_without_gdal_exceptions(self):
        """Same RuntimeError whether GDAL raises (exceptions on, default of GDAL 4) or returns None."""
        from osgeo import gdal

        path = str(Path(tempfile.gettempdir()) / "does" / "not" / "exist" / "a.gpkg")
        was_using = gdal.GetUseExceptions()
        try:
            for use in (True, False):
                if use:
                    gdal.UseExceptions()
                else:
                    gdal.DontUseExceptions()
                with self.assertRaises(RuntimeError) as context:
                    create_empty_geopackage(path)
                self.assertIn("cannot create the GeoPackage", str(context.exception))
        finally:
            gdal.UseExceptions() if was_using else gdal.DontUseExceptions()


class TestOsmAndColors(unittest.TestCase):
    def setUp(self):
        self.dest = Destination()

    def tearDown(self):
        self.dest.cleanup()

    def test_expression(self):
        expression = osmand_color_expression("#123456")
        self.assertEqual(evaluate(expression, "#ff1010a0"), "#1010a0")  # Android #AARRGGBB
        self.assertEqual(evaluate(expression, "#1010a0"), "#1010a0")
        self.assertEqual(evaluate(expression, None), "#123456")
        self.assertEqual(evaluate(expression, ""), "#123456")
        self.assertEqual(evaluate(expression, "red"), "#123456")

    def test_width_expression(self):
        expression = osmand_width_expression(0.26)
        for value, width in (("thin", 0.4), ("BOLD", 1.4), ("12", 1.8), ("30", 0.26), ("abc", 0.26), (None, 0.26)):
            self.assertAlmostEqual(float(evaluate(expression, value, "osmand_width")), width, msg=value)

    def test_track_width(self):
        """The track of Pic_Saint-Loup.gpx has osmand:width "bold": data-defined line width."""
        outcome = self.run_task([ImportJob(GPX_KIND_TRACK, HIKING, str(DIR_OSMAND_FILES / HIKING), "hiking")])
        layers = {layer.name(): layer for layer in add_imported_layers(self.dest, outcome.layers)}
        symbol_layer = layers["hiking_tracks"].renderer().symbol().symbolLayer(0)
        prop = symbol_layer.dataDefinedProperties().property(symbol_layer_property("StrokeWidth"))
        self.assertTrue(prop.isActive())
        context = QgsExpressionContext()
        context.setFields(layers["hiking_tracks"].fields())
        context.setFeature(next(layers["hiking_tracks"].getFeatures()))
        self.assertAlmostEqual(float(QgsExpression(prop.expressionString()).evaluate(context)), 1.4)

    def test_file_appearance(self):
        """Col_du_Vent.gpx gives colour #ff20a040 and width 12 px for the whole file (<gpx><extensions>)."""
        outcome = self.run_task([ImportJob(GPX_KIND_TRACK, BIKE, str(DIR_OSMAND_FILES / BIKE), "bike")])
        tracks = [layer for layer in outcome.layers if layer.gpkg_layer == "bike_tracks"][0]
        self.assertEqual(tracks.appearance, {"color": "#ff20a040", "width": "12"})
        layers = {layer.name(): layer for layer in add_imported_layers(self.dest, outcome.layers)}
        symbol_layer = layers["bike_tracks"].renderer().symbol().symbolLayer(0)
        self.assertEqual(symbol_layer.color().name(), "#20a040")
        self.assertAlmostEqual(symbol_layer.width(), 1.8)
        # no per-feature colour or width: no data-defined property
        self.assertFalse(symbol_layer.dataDefinedProperties().property(symbol_layer_property("StrokeColor")).isActive())
        # the track points are not styled as lines
        point_layer = layers["bike_track_points"].renderer().symbol().symbolLayer(0)
        self.assertNotEqual(point_layer.color().name(), "#20a040")

    def run_task(self, jobs, device_source=None):
        task = OsmAndImportTask(
            "test",
            jobs,
            self.dest.dest_gpkg,
            self.dest.dest_dir,
            QgsProject.instance().transformContext(),
            device_source,
        )
        self.assertTrue(task.run())
        return task.outcome

    def test_track_color(self):
        """The track of Pic_Saint-Loup.gpx has osmand:color #1010a0: its line takes this colour."""
        outcome = self.run_task([ImportJob(GPX_KIND_TRACK, HIKING, str(DIR_OSMAND_FILES / HIKING), "hiking")])
        layers = {layer.name(): layer for layer in add_imported_layers(self.dest, outcome.layers)}
        symbol_layer = layers["hiking_tracks"].renderer().symbol().symbolLayer(0)
        prop = symbol_layer.dataDefinedProperties().property(symbol_layer_property("StrokeColor"))
        self.assertTrue(prop.isActive())
        feature = next(layers["hiking_tracks"].getFeatures())
        context = QgsExpressionContext()
        context.setFields(layers["hiking_tracks"].fields())
        context.setFeature(feature)
        self.assertEqual(QgsExpression(prop.expressionString()).evaluate(context), "#1010a0")
        # the summit waypoint (osmand:color #e044bb) is a point: fill colour
        waypoint_layer = layers["hiking_waypoints"].renderer().symbol().symbolLayer(0)
        self.assertTrue(waypoint_layer.dataDefinedProperties().property(symbol_layer_property("FillColor")).isActive())

    def test_no_color(self):
        """A layer without osmand_color keeps its style."""
        outcome = self.run_task([ImportJob(GPX_KIND_TRACK, RECORDED, str(DIR_OSMAND_FILES / RECORDED), "rec")])
        layers = {layer.name(): layer for layer in add_imported_layers(self.dest, outcome.layers)}
        self.assertFalse(apply_osmand_colors(layers["rec_tracks"]))

    def test_favorites_colors(self):
        outcome = self.run_task(
            [
                ImportJob(
                    GPX_KIND_FAVORITES,
                    "favorites/favorites.gpx",
                    str(DIR_OSMAND_FILES / "favorites" / "favorites.gpx"),
                    "favorites",
                )
            ]
        )
        layer = add_imported_layers(self.dest, outcome.layers)[0]
        symbol_layer = layer.renderer().symbol().symbolLayer(0)
        self.assertTrue(symbol_layer.dataDefinedProperties().property(symbol_layer_property("FillColor")).isActive())
        self.assertIsNotNone(QgsProject.instance().layerTreeRoot().findGroup("Favorites"))


class FakeClient:
    """MTP client reading the test data as if it were a phone, recording what is copied."""

    copied = []

    def copy_from_device_to_exact(self, device, src_path, dst_exact):
        relative = src_path.split("PHONE/", 1)[1]
        FakeClient.copied.append(relative)
        Path(dst_exact).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(DIR_OSMAND_FILES / relative, dst_exact)

    def close(self):
        pass


class TestImportTask(unittest.TestCase):
    def setUp(self):
        self.dest = Destination()
        FakeClient.copied = []

    def tearDown(self):
        self.dest.cleanup()

    def make_task(self, jobs, device_source=None):
        return OsmAndImportTask(
            "test",
            jobs,
            self.dest.dest_gpkg,
            self.dest.dest_dir,
            QgsProject.instance().transformContext(),
            device_source,
        )

    def test_local_folder(self):
        root = DIR_OSMAND_FILES
        jobs = [
            ImportJob(JOB_AVNOTES, "avnotes", str(root / "avnotes")),
            ImportJob(GPX_KIND_ITINERARY, "itinerary.gpx", str(root / "itinerary.gpx"), "itinerary"),
            ImportJob(GPX_KIND_TRACK, RECORDED, str(root / RECORDED), "2024-03-14_15-36_Thu"),
            ImportJob(GPX_KIND_TRACK, "tracks/missing.gpx", str(root / "tracks" / "missing.gpx"), "missing"),
        ]
        task = self.make_task(jobs)
        self.assertTrue(task.run())
        outcome = task.outcome
        self.assertFalse(outcome.cancelled)
        self.assertEqual(outcome.failed, [])
        names = {layer.gpkg_layer for layer in outcome.layers}
        self.assertTrue({"audio", "picture", "video", "2024-03-14_15-36_Thu_tracks"} <= names)
        self.assertEqual(outcome.avnotes_without_location, ["Audio_2026-11-28_12-15-00.3gp"])
        # nothing in the project until the main thread adds the layers
        self.assertEqual(len(QgsProject.instance().mapLayers()), 0)
        added = add_imported_layers(self.dest, outcome.layers)
        self.assertEqual(len(added), len(outcome.layers))
        # each layer knows the file it comes from (tracks already imported are shown in the window)
        from OsmAnd_bridge.core.tracks import SOURCE_PROPERTY

        sources = {layer.customProperty(SOURCE_PROPERTY) for layer in added}
        self.assertEqual(sources, {"avnotes", "itinerary.gpx", RECORDED})
        self.assertFalse(self.dest.extent.isEmpty())
        root_node = QgsProject.instance().layerTreeRoot()
        for group in ("Audiovisual notes", "Tracks", "Track points"):
            self.assertIsNotNone(root_node.findGroup(group), group)

    def test_without_track_points(self):
        """Plugin setting "import the track points" off: only the other layers are written."""
        task = OsmAndImportTask(
            "test",
            [ImportJob(GPX_KIND_TRACK, RECORDED, str(DIR_OSMAND_FILES / RECORDED), "rec")],
            self.dest.dest_gpkg,
            self.dest.dest_dir,
            QgsProject.instance().transformContext(),
            skip_layers=("track_points",),
        )
        task.run()
        names = {layer.gpkg_layer for layer in task.outcome.layers}
        self.assertIn("rec_tracks", names)
        self.assertNotIn("rec_track_points", names)

    def test_destination_is_the_osmand_folder(self):
        """Destination folder = OsmAnd folder: the AV notes are imported where they are."""
        osmand = Path(self.dest.dest_dir)
        shutil.copytree(DIR_OSMAND_FILES / "avnotes", osmand / "avnotes")
        before = {p.name: p.read_bytes() for p in (osmand / "avnotes").iterdir()}
        task = self.make_task([ImportJob(JOB_AVNOTES, "avnotes", str(osmand / "avnotes"))])
        task.run()
        self.assertEqual(task.outcome.failed, [])
        self.assertEqual({layer.gpkg_layer for layer in task.outcome.layers}, {"audio", "picture", "video"})
        self.assertEqual({p.name: p.read_bytes() for p in (osmand / "avnotes").iterdir()}, before)

    def test_note_not_copied(self):
        """A note file that cannot be copied is reported; the other notes are imported."""
        from unittest import mock

        from OsmAnd_bridge.core import import_task
        from OsmAnd_bridge.core.avnotes import copy_note_file

        blocked = "Mon rond-point Photo_2026-11-28_12-12-00_xVygQgkE--_2.jpg"

        def copy_or_fail(source, destination):
            if Path(source).name == blocked:
                raise PermissionError("denied")
            copy_note_file(source, destination)

        task = self.make_task([ImportJob(JOB_AVNOTES, "avnotes", str(DIR_OSMAND_FILES / "avnotes"))])
        with mock.patch.object(import_task, "copy_note_file", side_effect=copy_or_fail):
            task.run()
        self.assertEqual(task.outcome.failed, [f"avnotes/{blocked}"])
        picture = QgsVectorLayer(f"{self.dest.dest_gpkg}|layername=picture", "picture", "ogr")
        self.assertEqual(picture.featureCount(), 1)  # 2 photos, 1 not copied
        audio = QgsVectorLayer(f"{self.dest.dest_gpkg}|layername=audio", "audio", "ogr")
        self.assertEqual(audio.featureCount(), 2)

    def test_favorites_fingerprint(self):
        """Favorites and itinerary layers keep the SHA-1 of their file (see core.already_imported)."""
        from OsmAnd_bridge.core.already_imported import SOURCE_SHA1_PROPERTY, file_sha1

        favorites = DIR_OSMAND_FILES / "favorites" / "favorites.gpx"
        task = self.make_task(
            [
                ImportJob("favorites", "favorites/favorites.gpx", str(favorites), "favorites"),
                ImportJob(GPX_KIND_TRACK, RECORDED, str(DIR_OSMAND_FILES / RECORDED), "rec"),
            ]
        )
        task.run()
        by_source = {}
        for layer in task.outcome.layers:
            by_source.setdefault(layer.source, set()).add(layer.source_sha1)
        self.assertEqual(by_source["favorites/favorites.gpx"], {file_sha1(str(favorites))})
        self.assertEqual(by_source[RECORDED], {""})  # tracks: not fingerprinted
        added = add_imported_layers(self.dest, task.outcome.layers)
        fingerprinted = [layer for layer in added if layer.customProperty(SOURCE_SHA1_PROPERTY)]
        self.assertEqual(len(fingerprinted), 1)

    def test_known_notes_skipped(self):
        """AV notes already in the project are neither copied nor imported again."""
        known = frozenset({"xVygQgkE--.1.jpg", "xVygQgkE--.1.mp4"})
        task = self.make_task([ImportJob(JOB_AVNOTES, "avnotes", str(DIR_OSMAND_FILES / "avnotes"), skip_names=known)])
        task.run()
        self.assertEqual({layer.gpkg_layer for layer in task.outcome.layers}, {"audio", "picture"})  # no video left
        copied = {p.name for p in (Path(self.dest.dest_dir) / "avnotes").iterdir()}
        self.assertFalse(copied & known)
        self.assertEqual(len(copied), 3)

    def test_cancel(self):
        task = self.make_task([ImportJob(GPX_KIND_TRACK, RECORDED, str(DIR_OSMAND_FILES / RECORDED), "rec")])
        task.cancel()
        task.run()
        self.assertTrue(task.outcome.cancelled)
        self.assertEqual(task.outcome.layers, [])

    def test_failed_file(self):
        """A file that cannot be read is reported, the next files are imported."""
        with tempfile.TemporaryDirectory() as tmp:
            broken = Path(tmp, "broken.gpx")
            broken.write_text("<gpx><trk><trkseg><trkpt lat='1' lon='2'></trk>")  # not XML
            jobs = [
                ImportJob(GPX_KIND_TRACK, "tracks/broken.gpx", str(broken), "broken"),
                ImportJob(GPX_KIND_TRACK, RECORDED, str(DIR_OSMAND_FILES / RECORDED), "rec"),
            ]
            task = self.make_task(jobs)
            task.run()
        self.assertIn("rec_tracks", {layer.gpkg_layer for layer in task.outcome.layers})

    def test_phone(self):
        """On a phone, only the selected track and the located AV notes are copied."""
        with tempfile.TemporaryDirectory() as local_root:
            avnotes = sorted(p.name for p in (DIR_OSMAND_FILES / "avnotes").iterdir())
            source = DeviceSource(
                device="Phone",
                root="PHONE",
                local_root=local_root,
                tracks=tracks_from_listing([(RECORDED[len("tracks/") :], 1, 1.0), (HIKING[len("tracks/") :], 1, 1.0)]),
                avnotes=avnotes,
                client_factory=FakeClient,
            )
            jobs = [
                ImportJob(JOB_AVNOTES, "avnotes", f"{local_root}/avnotes", from_device=True),
                ImportJob(GPX_KIND_TRACK, HIKING, f"{local_root}/{HIKING}", "Hiking_Pic_Saint-Loup", from_device=True),
            ]
            task = self.make_task(jobs, source)
            self.assertTrue(task.run())
            self.assertTrue(Path(local_root, HIKING).is_file())
            self.assertFalse(Path(local_root, RECORDED).exists())

        self.assertEqual(task.outcome.failed, [])
        self.assertIn(HIKING, FakeClient.copied)
        self.assertNotIn(RECORDED, FakeClient.copied)
        # the AV note without location is not even copied
        self.assertNotIn("avnotes/Audio_2026-11-28_12-15-00.3gp", FakeClient.copied)
        self.assertEqual(len([c for c in FakeClient.copied if c.startswith("avnotes/")]), 5)
        copied_notes = sorted(p.name for p in Path(self.dest.dest_dir, "avnotes").iterdir())
        self.assertEqual(len(copied_notes), 5)
        names = {layer.gpkg_layer for layer in task.outcome.layers}
        self.assertIn("Hiking_Pic_Saint-Loup_tracks", names)

    def test_phone_unreachable(self):
        """If the phone cannot be opened, every file is reported as not imported."""

        def unreachable():
            raise RuntimeError("phone unplugged")

        source = DeviceSource("Phone", "PHONE", "unused", client_factory=unreachable)
        jobs = [
            ImportJob(GPX_KIND_TRACK, HIKING, "unused/a.gpx", "a", from_device=True),
            ImportJob(GPX_KIND_TRACK, RECORDED, "unused/b.gpx", "b", from_device=True),
        ]
        task = self.make_task(jobs, source)
        self.assertTrue(task.run())
        self.assertEqual(task.outcome.failed, [HIKING, RECORDED])


if __name__ == "__main__":
    unittest.main()
