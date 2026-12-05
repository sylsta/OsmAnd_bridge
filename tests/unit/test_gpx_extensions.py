#! python3  # noqa: E265

"""Copy of GPX files that makes GDAL read their OsmAnd extensions (no QGIS needed)."""

import unittest
from pathlib import Path

from OsmAnd_bridge.core.gpx_extensions import OGR_NAMESPACE_ATTRIBUTE, add_ogr_namespace

DIR_OSMAND_FILES = Path(__file__).parents[1] / "fixtures" / "osmand_files"


class TestAddOgrNamespace(unittest.TestCase):
    def test_osmand_track(self):
        """The attribute goes on the root element, after the XML declaration; nothing else changes."""
        data = (DIR_OSMAND_FILES / "tracks" / "rec" / "2024-03-14_15-36_Thu.gpx").read_bytes()
        result = add_ogr_namespace(data)
        self.assertTrue(result.startswith(b"<?xml version='1.0' encoding='UTF-8' standalone='yes' ?>"))
        self.assertIn(b'<gpx xmlns:ogr="http://osgeo.org/gdal" version="1.1"', result)
        self.assertEqual(result.replace(OGR_NAMESPACE_ATTRIBUTE, b"", 1), data)

    def test_all_fixtures(self):
        for gpx in DIR_OSMAND_FILES.rglob("*.gpx"):
            data = gpx.read_bytes()
            result = add_ogr_namespace(data)
            if b"<extensions" in data:
                self.assertEqual(result.count(b"xmlns:ogr"), 1, gpx.name)
            else:
                self.assertIsNone(result, gpx.name)

    def test_not_needed(self):
        self.assertIsNone(add_ogr_namespace(b'<gpx version="1.1"><wpt lat="1" lon="2"/></gpx>'))
        self.assertIsNone(add_ogr_namespace(b'<gpx xmlns:ogr="http://osgeo.org/gdal"><wpt><extensions/></wpt></gpx>'))
        self.assertIsNone(add_ogr_namespace(b"<extensions/>"))

    def test_root_tag_forms(self):
        """<gpx> without attributes, on several lines; <gpxx:...> elements are not the root."""
        self.assertEqual(
            add_ogr_namespace(b"<gpx><extensions/></gpx>"), b"<gpx" + OGR_NAMESPACE_ATTRIBUTE + b"><extensions/></gpx>"
        )
        data = b'<!-- <gpxx:x> -->\n<gpx\n  version="1.1"><extensions/></gpx>'
        self.assertEqual(add_ogr_namespace(data).count(OGR_NAMESPACE_ATTRIBUTE), 1)
        self.assertIn(b"<gpx" + OGR_NAMESPACE_ATTRIBUTE + b"\n", add_ogr_namespace(data))


if __name__ == "__main__":
    unittest.main()
