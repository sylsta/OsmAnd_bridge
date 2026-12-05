#! python3  # noqa: E265

"""OsmAnd colours and widths (no QGIS needed; expressions evaluated in tests/qgis)."""

import tempfile
import unittest
from pathlib import Path

from OsmAnd_bridge.core.osmand_style import (
    normalize_osmand_color,
    osmand_color_expression,
    osmand_width_expression,
    osmand_width_mm,
    read_gpx_appearance,
)

DIR_TRACKS = Path(__file__).parents[1] / "fixtures" / "osmand_files" / "tracks"


class TestColorExpression(unittest.TestCase):
    def test_expression(self):
        expression = osmand_color_expression("#e31a1c")
        self.assertIn("'#e31a1c'", expression)
        self.assertIn('"osmand_color"', expression)
        self.assertTrue(expression.startswith("CASE ") and expression.endswith(" END"))

    def test_bad_default(self):
        for value in ("red", "#12345", "#1234567g", "'); drop"):
            with self.assertRaises(ValueError):
                osmand_color_expression(value)

    def test_normalize(self):
        self.assertEqual(normalize_osmand_color("#FF1010A0"), "#1010a0")
        self.assertEqual(normalize_osmand_color(" #1010A0 "), "#1010a0")
        for value in (None, "", "red", "#123", "#ff1010a0aa"):
            self.assertIsNone(normalize_osmand_color(value), value)


class TestWidth(unittest.TestCase):
    def test_width_mm(self):
        self.assertEqual(osmand_width_mm("thin"), 0.4)
        self.assertEqual(osmand_width_mm("Medium"), 0.8)
        self.assertEqual(osmand_width_mm("bold"), 1.4)
        self.assertEqual(osmand_width_mm("1"), 0.15)
        self.assertEqual(osmand_width_mm("12"), 1.8)
        self.assertEqual(osmand_width_mm("24"), 3.6)
        for value in (None, "", "0", "25", "huge", "1.5", "-3"):
            self.assertIsNone(osmand_width_mm(value), value)

    def test_expression(self):
        expression = osmand_width_expression(0.26)
        self.assertIn('"osmand_width"', expression)
        self.assertIn("ELSE 0.26", expression)
        self.assertNotIn("BETWEEN", expression)  # QGIS >= 3.26 only

    def test_bad_default(self):
        with self.assertRaises(ValueError):
            osmand_width_expression("thick")


class TestReadGpxAppearance(unittest.TestCase):
    def test_file_level(self):
        """Col_du_Vent.gpx gives its colour and width in the <extensions> of <gpx>."""
        self.assertEqual(
            read_gpx_appearance(str(DIR_TRACKS / "Bike" / "Col_du_Vent.gpx")), {"color": "#ff20a040", "width": "12"}
        )

    def test_track_level_only(self):
        """Colour and width of a <trk> are read by GDAL, not here."""
        self.assertEqual(read_gpx_appearance(str(DIR_TRACKS / "Hiking" / "Pic_Saint-Loup.gpx")), {})

    def test_no_appearance(self):
        self.assertEqual(read_gpx_appearance(str(DIR_TRACKS / "rec" / "2024-03-14_15-36_Thu.gpx")), {})

    def test_broken_or_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            broken = Path(tmp, "broken.gpx")
            broken.write_text("<gpx><extensions><osmand:color>")
            self.assertEqual(read_gpx_appearance(str(broken)), {})
            self.assertEqual(read_gpx_appearance(str(Path(tmp, "missing.gpx"))), {})


if __name__ == "__main__":
    unittest.main()
