#! python3  # noqa: E265

"""Listing of the tracks recorded by OsmAnd (no QGIS needed)."""

import os
import tempfile
import unittest
from pathlib import Path

from OsmAnd_bridge.core.tracks import find_recorded_tracks, human_readable_size

DIR_OSMAND_FILES = Path(__file__).parents[1] / "fixtures" / "osmand_files"


class TestFindRecordedTracks(unittest.TestCase):
    def test_fixtures(self):
        names = [t.relative_path for t in find_recorded_tracks(DIR_OSMAND_FILES)]
        self.assertEqual(
            names,
            [
                "2024-03-14_15-36_Thu.gpx",
                "2024-03-21_16-59_Thu.gpx",
                "2024-03-22_18-11_Fri.gpx",
                "2024-05-17_09-31_Fri.gpx",
            ],
        )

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

            tracks = find_recorded_tracks(root)
            self.assertEqual(
                [t.relative_path for t in tracks],
                ["2026-10-01_10-00_Thu.gpx", "2026-11/2026-11-28_12-10_Sat.gpx", "2026-12/2026-12-05_16-55_Sat.GPX"],
            )
            self.assertEqual(tracks[0].size, len("<gpx/>"))
            self.assertEqual(tracks[0].modified, 1_759_312_800)
            self.assertRegex(tracks[0].modified_text, r"^2025-10-01 \d\d:\d\d:00$")

    def test_no_tracks_folder(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertEqual(find_recorded_tracks(root), [])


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
