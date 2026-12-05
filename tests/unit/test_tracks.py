#! python3  # noqa: E265

"""Listing of the GPX tracks of OsmAnd (no QGIS needed)."""

import os
import tempfile
import unittest
from pathlib import Path

from OsmAnd_bridge.core.tracks import (
    already_imported,
    find_tracks,
    human_readable_size,
    is_recorded_track,
    track_layer_prefix,
    unique_name,
)

DIR_OSMAND_FILES = Path(__file__).parents[1] / "fixtures" / "osmand_files"


class TestFindTracks(unittest.TestCase):
    def test_fixtures(self):
        """Recorded tracks first, then the other tracks (planned routes, imported tracks...)."""
        tracks = find_tracks(DIR_OSMAND_FILES)
        self.assertEqual(
            [t.relative_path for t in tracks],
            [
                "rec/2024-03-14_15-36_Thu.gpx",
                "rec/2024-03-21_16-59_Thu.gpx",
                "rec/2024-03-22_18-11_Fri.gpx",
                "rec/2024-05-17_09-31_Fri.gpx",
                "Bike/Col_du_Vent.gpx",
                "Hiking/Pic_Saint-Loup.gpx",
            ],
        )
        self.assertEqual([t.recorded for t in tracks], [True] * 4 + [False, False])

    def test_monthly_sub_folders(self):
        """OsmAnd can store recorded tracks in tracks/rec/<yyyy-MM>/: they are listed too."""
        with tempfile.TemporaryDirectory() as root:
            rec = Path(root, "tracks", "rec")
            (rec / "2026-11").mkdir(parents=True)
            (rec / "2026-12").mkdir()
            for path in (
                "2026-10-01_10-00_Thu.gpx",
                "2026-11/2026-11-28_12-10_Sat.gpx",
                "2026-12/2026-12-05_16-55_Sat.GPX",
            ):
                (rec / path).write_text("<gpx/>")
            (rec / "2026-12" / "notes.txt").write_text("not a track")
            os.utime(rec / "2026-10-01_10-00_Thu.gpx", (1_759_312_800, 1_759_312_800))

            tracks = find_tracks(root)
            self.assertEqual(
                [t.relative_path for t in tracks],
                [
                    "rec/2026-10-01_10-00_Thu.gpx",
                    "rec/2026-11/2026-11-28_12-10_Sat.gpx",
                    "rec/2026-12/2026-12-05_16-55_Sat.GPX",
                ],
            )
            self.assertEqual(tracks[0].size, len("<gpx/>"))
            self.assertEqual(tracks[0].modified, 1_759_312_800)
            self.assertRegex(tracks[0].modified_text, r"^2025-10-01 \d\d:\d\d:00$")

    def test_other_folders(self):
        """Tracks outside rec/ are listed after the recorded ones, hidden ones are skipped."""
        with tempfile.TemporaryDirectory() as root:
            tracks_dir = Path(root, "tracks")
            for path in (
                "rec/2026-12-05_16-55_Sat.gpx",
                "zz_imported.gpx",
                "Bike/day 1.gpx",
                "Bike/Alps/col.gpx",
                ".trash/deleted.gpx",
                "Bike/.hidden.gpx",
                "recorded/not_rec.gpx",
            ):
                (tracks_dir / path).parent.mkdir(parents=True, exist_ok=True)
                (tracks_dir / path).write_text("<gpx/>")
            (tracks_dir / "folder.gpx").mkdir()  # a folder, not a file

            self.assertEqual(
                [t.relative_path for t in find_tracks(root)],
                [
                    "rec/2026-12-05_16-55_Sat.gpx",
                    "Bike/Alps/col.gpx",
                    "Bike/day 1.gpx",
                    "recorded/not_rec.gpx",
                    "zz_imported.gpx",
                ],
            )

    def test_no_tracks_folder(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertEqual(find_tracks(root), [])


class TestTrackNames(unittest.TestCase):
    def test_is_recorded_track(self):
        self.assertTrue(is_recorded_track("rec/2024-03-14_15-36_Thu.gpx"))
        self.assertTrue(is_recorded_track("rec/2026-12/2026-12-05_16-55_Sat.gpx"))
        self.assertFalse(is_recorded_track("Hiking/Pic_Saint-Loup.gpx"))
        self.assertFalse(is_recorded_track("recorded/a.gpx"))
        self.assertFalse(is_recorded_track("rec.gpx"))

    def test_layer_prefix(self):
        """Recorded tracks keep their former layer names; other tracks carry their folders."""
        self.assertEqual(track_layer_prefix("rec/2024-03-14_15-36_Thu.gpx"), "2024-03-14_15-36_Thu")
        self.assertEqual(track_layer_prefix("rec/2026-12/2026-12-05_16-55_Sat.gpx"), "2026-12-05_16-55_Sat")
        self.assertEqual(track_layer_prefix("Hiking/Pic_Saint-Loup.gpx"), "Hiking_Pic_Saint-Loup")
        self.assertEqual(track_layer_prefix("Bike/Alps/col.gpx"), "Bike_Alps_col")
        self.assertEqual(track_layer_prefix("imported.gpx"), "imported")

    def test_unique_name(self):
        used = set()
        self.assertEqual(unique_name("itinerary", used), "itinerary")
        self.assertEqual(unique_name("itinerary", used), "itinerary_2")
        self.assertEqual(unique_name("Itinerary", used), "Itinerary_3")  # GeoPackage names ignore case
        self.assertEqual(unique_name("favorites", used), "favorites")
        self.assertEqual(used, {"itinerary", "itinerary_2", "itinerary_3", "favorites"})


class TestAlreadyImported(unittest.TestCase):
    TRACKS = ["rec/2026-12-05_15-05_Sat.gpx", "rec/2026-12-05_17-02_Sat.gpx", "Hiking/Pic.gpx", "Bike/col.gpx"]

    def test_source_property(self):
        """Layers made by this version know the file they come from."""
        layers = [("tracks/rec/2026-12-05_15-05_Sat.gpx", "whatever_tracks"), ("tracks/Hiking/Pic.gpx", None)]
        self.assertEqual(already_imported(self.TRACKS, layers), {"rec/2026-12-05_15-05_Sat.gpx", "Hiking/Pic.gpx"})

    def test_layer_name_of_former_versions(self):
        """Without the property, a recorded track is found by its GeoPackage layer name (any type, any case)."""
        layers = [(None, "2026-12-05_17-02_Sat_track_points"), (None, "Bike_col_tracks"), (None, None)]
        # Bike_col_tracks could also come from a file "Bike_col.gpx": names are trusted for recorded tracks only
        self.assertEqual(already_imported(self.TRACKS, layers), {"rec/2026-12-05_17-02_Sat.gpx"})
        self.assertEqual(already_imported(["rec/a.gpx"], [(None, "A_TRACKS")]), {"rec/a.gpx"})

    def test_nothing(self):
        self.assertEqual(already_imported(self.TRACKS, []), set())
        self.assertEqual(already_imported(self.TRACKS, [("avnotes", "audio"), (None, "favorites_waypoints")]), set())


class TestHumanReadableSize(unittest.TestCase):
    def test_sizes(self):
        self.assertEqual(human_readable_size(0), "0 bytes")
        self.assertEqual(human_readable_size(1023), "1023 bytes")
        self.assertEqual(human_readable_size(1024), "1 KB")
        self.assertEqual(human_readable_size(10 * 1024 + 500), "10 KB")
        self.assertEqual(human_readable_size(3 * 1024**2), "3 MB")
        self.assertEqual(human_readable_size(2 * 1024**7), "2048 EB")


if __name__ == "__main__":
    unittest.main()
