#! python3  # noqa: E265

"""Test the decoding of AV notes file names (no QGIS needed).

The reference implementation is the OpenStreetMap shortlink code bundled in
extra_packages/openstreetmap_ng (it imports cython, which is stubbed here).
"""

import importlib.util
import random
import sys
import types
import unittest
from pathlib import Path

from OsmAnd_bridge.core.avnotes import parse_avnote_file_name
from OsmAnd_bridge.core.shortcode import decode_short_code

DIR_PLUGIN = Path(__file__).parents[2] / "OsmAnd_bridge"
DIR_AVNOTES = Path(__file__).parents[1] / "fixtures" / "osmand_files" / "avnotes"


def _load_osm_reference():
    """Load the OSM shortlink module without cython."""
    sys.modules.setdefault("cython", types.SimpleNamespace(uint=int, ulonglong=int, int=int))
    path = DIR_PLUGIN / "extra_packages" / "openstreetmap_ng" / "shortlink.py"
    spec = importlib.util.spec_from_file_location("osm_shortlink", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestDecodeShortCode(unittest.TestCase):
    """decode_short_code returns [latitude, longitude, zoom]."""

    @classmethod
    def setUpClass(cls):
        cls.osm = _load_osm_reference()

    def test_fixture_file(self):
        """A real AV note of the test data set, recorded in Montpellier."""
        lat, lon, _ = decode_short_code(Path("xVygQgkE--.1.jpg").stem)
        self.assertAlmostEqual(lat, 43.61592, places=4)
        self.assertAlmostEqual(lon, 3.87337, places=4)

    def test_same_as_osm_for_fixtures(self):
        """Every AV note of the test data set decodes like the OSM reference."""
        files = list(DIR_AVNOTES.glob("*.*"))
        self.assertTrue(files)
        for file in files:
            note = parse_avnote_file_name(file.name)
            if note is None or note.short_link is None:  # e.g. a note taken without location
                continue
            code = note.short_link
            lat, lon, zoom = decode_short_code(code)
            ref_lon, ref_lat, ref_zoom = self.osm.shortlink_decode(code)
            self.assertAlmostEqual(lat, ref_lat, places=9, msg=file.name)
            self.assertAlmostEqual(lon, ref_lon, places=9, msg=file.name)
            self.assertEqual(zoom, ref_zoom, msg=file.name)

    def test_code_without_suffix(self):
        """A code with no '-' nor extension (zoom multiple of 3) decodes correctly."""
        for code in ("xVygQgkE", "0Az57P2d"):
            lat, lon, zoom = decode_short_code(code)
            ref_lon, ref_lat, ref_zoom = self.osm.shortlink_decode(code)
            self.assertAlmostEqual(lat, ref_lat, places=9)
            self.assertAlmostEqual(lon, ref_lon, places=9)
            self.assertEqual(zoom, ref_zoom)

    def test_round_trip_random_points(self):
        """Points encoded by OSM are decoded back within a few metres."""
        rng = random.Random(42)
        for _ in range(500):
            lon, lat = rng.uniform(-180, 179.9), rng.uniform(-90, 89.9)
            for zoom in (16, 17, 18):
                code = self.osm.shortlink_encode(lon, lat, zoom)
                d_lat, d_lon, d_zoom = decode_short_code(f"{code}.1")
                self.assertAlmostEqual(d_lat, lat, delta=1e-4)
                self.assertAlmostEqual(d_lon, lon, delta=1e-4)
                self.assertEqual(d_zoom, zoom)


if __name__ == "__main__":
    unittest.main()
