#! python3  # noqa: E265

"""Favorites, itinerary and AV notes already in the project (no QGIS needed)."""

import hashlib
import tempfile
import unittest
from pathlib import Path

from OsmAnd_bridge.core.already_imported import (
    ProjectLayer,
    file_sha1,
    imported_note_names,
    unchanged_files,
)

FAV = "favorites/favorites.gpx"
GROUP = "favorites/favorites-Restaurants.gpx"


class TestFileSha1(unittest.TestCase):
    def test_sha1(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "a.gpx")
            path.write_bytes(b"<gpx/>")
            self.assertEqual(file_sha1(str(path)), hashlib.sha1(b"<gpx/>").hexdigest())
            self.assertIsNone(file_sha1(str(Path(tmp, "missing.gpx"))))


class TestUnchangedFiles(unittest.TestCase):
    def test_same_content(self):
        layers = [ProjectLayer(FAV, "aaa", "favorites_waypoints"), ProjectLayer(GROUP, "bbb", "x")]
        self.assertEqual(unchanged_files({FAV: "aaa", GROUP: "bbb"}, layers), {FAV, GROUP})

    def test_changed_content(self):
        """New favorites since the last import: the file is imported again."""
        layers = [ProjectLayer(FAV, "aaa", "favorites_waypoints")]
        self.assertEqual(unchanged_files({FAV: "ccc"}, layers), set())
        self.assertEqual(unchanged_files({FAV: None}, layers), set())  # file not readable

    def test_former_versions(self):
        """No property: the GeoPackage layer name the plugin gives to the file is enough."""
        layers = [ProjectLayer(None, None, "Favorites-Restaurants_waypoints"), ProjectLayer(None, None, "audio")]
        self.assertEqual(unchanged_files({FAV: "aaa", GROUP: "bbb"}, layers), {GROUP})
        self.assertEqual(
            unchanged_files({"itinerary.gpx": "i"}, [ProjectLayer(None, None, "itinerary_waypoints")]),
            {"itinerary.gpx"},
        )

    def test_property_wins_over_name(self):
        """A layer of this version is judged by its source and SHA-1, not by its name."""
        layers = [ProjectLayer(FAV, "old", "favorites_waypoints")]
        self.assertEqual(unchanged_files({FAV: "new"}, layers), set())

    def test_nothing(self):
        self.assertEqual(unchanged_files({FAV: "aaa"}, []), set())
        self.assertEqual(unchanged_files({}, [ProjectLayer(FAV, "aaa")]), set())


class TestImportedNoteNames(unittest.TestCase):
    def test_names(self):
        layers = [
            ProjectLayer("avnotes", None, "audio", frozenset({"a.3gp"})),
            ProjectLayer(None, None, "Picture", frozenset({"p.jpg"})),  # former version
            ProjectLayer("tracks/rec/x.gpx", None, "audio", frozenset({"not a note"})),  # named "audio" by chance
            ProjectLayer(None, None, "favorites_waypoints", frozenset({"no"})),
        ]
        self.assertEqual(imported_note_names(layers), {"a.3gp", "p.jpg"})
        self.assertEqual(imported_note_names([]), set())


if __name__ == "__main__":
    unittest.main()
