#! python3  # noqa: E265

"""Search of the OsmAnd favorites files (no QGIS needed)."""

import tempfile
import unittest
from pathlib import Path

from OsmAnd_bridge.core.favorites import favorites_group_name, find_favorites_files, is_favorites_file_name

DIR_OSMAND_FILES = Path(__file__).parents[1] / "fixtures" / "osmand_files"


class TestFavoritesFileNames(unittest.TestCase):
    def test_favorites_names(self):
        for name in ("favorites.gpx", "favorites-Restaurants.gpx", "favorites-Mes lieux.gpx", "favourites.gpx"):
            self.assertTrue(is_favorites_file_name(name), name)

    def test_other_names(self):
        for name in (
            "favorites.gpx.bak",
            "favorites-Restaurants.gpx.new",
            "itinerary.gpx",
            "favoritesRestaurants.gpx",
            "favourites-Restaurants.gpx",
            "Favorites.gpx",
        ):
            self.assertFalse(is_favorites_file_name(name), name)

    def test_group_name(self):
        self.assertEqual(favorites_group_name("favorites-Restaurants.gpx"), "Restaurants")
        self.assertEqual(favorites_group_name("favorites-A-B.gpx"), "A-B")
        self.assertEqual(favorites_group_name("favorites.gpx"), "")
        self.assertEqual(favorites_group_name("favourites.gpx"), "")


class TestFindFavoritesFiles(unittest.TestCase):
    def test_fixtures(self):
        """The test data set holds the default file and one group file."""
        names = [p.name for p in find_favorites_files(DIR_OSMAND_FILES)]
        self.assertEqual(names, ["favorites.gpx", "favorites-Restaurants.gpx"])

    def test_groups_only(self):
        """Favorites all in groups: no favorites.gpx, the group files are still found."""
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root, "favorites")
            folder.mkdir()
            for name in ("favorites-Work.gpx", "favorites-Home.gpx", "favorites-Home.gpx.bak", "notes.txt"):
                (folder / name).write_text("<gpx/>")
            names = [p.name for p in find_favorites_files(root)]
            self.assertEqual(names, ["favorites-Home.gpx", "favorites-Work.gpx"])

    def test_order(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root, "favorites")
            folder.mkdir()
            for name in ("favourites.gpx", "favorites-b.gpx", "favorites.gpx", "favorites-A.gpx"):
                (folder / name).write_text("<gpx/>")
            names = [p.name for p in find_favorites_files(root)]
            self.assertEqual(names, ["favorites.gpx", "favorites-A.gpx", "favorites-b.gpx", "favourites.gpx"])

    def test_no_favorites_folder(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertEqual(find_favorites_files(root), [])
            self.assertEqual(find_favorites_files(Path(root, "does_not_exist")), [])


if __name__ == "__main__":
    unittest.main()
