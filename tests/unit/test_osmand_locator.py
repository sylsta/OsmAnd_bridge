#! python3  # noqa: E265

"""Search of the OsmAnd data folder on a device (no QGIS needed).

Devices are faked with a nested dict: a dict is a folder, None is a file.
"""

import os
import tempfile
import unittest
from pathlib import Path

from OsmAnd_bridge.core.osmand_locator import (
    OsmandCandidate,
    best_osmand_candidate,
    describe_candidate,
    find_osmand_candidates,
    format_modification_time,
    join_device_path,
)

USER_DATA = {"tracks": {"rec": {}}, "favorites": {}, "avnotes": {}, "itinerary.gpx": None, "voice": {}}


def fake_device(tree: dict):
    """Return (list_folder, calls) for a device described by a nested dict."""
    calls = []

    def list_folder(path: str):
        calls.append(path)
        node = tree
        for part in [p for p in path.split("/") if p]:
            if not isinstance(node, dict) or part not in node:
                raise FileNotFoundError(path)
            node = node[part]
        if not isinstance(node, dict):
            raise NotADirectoryError(path)
        return list(node)

    return list_folder, calls


def android(data=None, media=None, obb=None) -> dict:
    """Build an 'Android' folder."""
    return {"Android": {"data": data or {}, "media": media or {}, "obb": obb or {}}}


class TestJoinDevicePath(unittest.TestCase):
    def test_join(self):
        self.assertEqual(join_device_path("", "Android/data"), "Android/data")
        self.assertEqual(
            join_device_path("Internal", "/Android/data/", "net.osmand"), "Internal/Android/data/net.osmand"
        )


class TestFindOsmandCandidates(unittest.TestCase):
    def test_media_plus(self):
        """Usual case: OsmAnd+ in Android/media of the internal storage."""
        tree = {"Internal": android(media={"net.osmand.plus": {"files": USER_DATA}})}
        candidates = find_osmand_candidates(fake_device(tree)[0])
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0].path, "Internal/Android/media/net.osmand.plus/files")
        self.assertEqual(candidates[0].package, "net.osmand.plus")
        self.assertEqual(candidates[0].markers, ("tracks", "favorites", "avnotes", "itinerary.gpx"))

    def test_voice_only_is_not_user_data(self):
        """A folder with only 'voice' (installed with the app) is not a candidate."""
        tree = {"Internal": android(data={"net.osmand": {"files": {"voice": {}}}})}
        self.assertEqual(find_osmand_candidates(fake_device(tree)[0]), [])

    def test_no_itinerary_is_not_osmand_folder(self):
        """Without itinerary.gpx, a folder is dropped even if tracks, favorites and avnotes exist."""
        no_itinerary = {k: v for k, v in USER_DATA.items() if k != "itinerary.gpx"}
        tree = {
            "Internal": android(
                data={"net.osmand.plus": {"files": no_itinerary}},
                media={"net.osmand.plus": {"files": {"itinerary.gpx": None}}},
            )
        }
        candidates = find_osmand_candidates(fake_device(tree)[0])
        self.assertEqual([c.path for c in candidates], ["Internal/Android/media/net.osmand.plus/files"])

    def test_itinerary_only_is_enough(self):
        """A fresh OsmAnd folder holds only itinerary.gpx: it is a candidate."""
        tree = {"Internal": android(media={"net.osmand": {"files": {"itinerary.gpx": None, "voice": {}}}})}
        candidate = best_osmand_candidate(fake_device(tree)[0])
        self.assertEqual(candidate.markers, ("itinerary.gpx",))

    def test_best_score_wins_over_order(self):
        """Old leftovers in Android/data lose against the folder actually used."""
        tree = {
            "Internal": android(
                data={"net.osmand": {"files": {"favorites": {}, "itinerary.gpx": None, "voice": {}}}},
                media={"net.osmand.plus": {"files": USER_DATA}},
            )
        }
        candidates = find_osmand_candidates(fake_device(tree)[0])
        self.assertEqual(
            [c.path for c in candidates],
            [
                "Internal/Android/media/net.osmand.plus/files",
                "Internal/Android/data/net.osmand/files",
            ],
        )

    def test_ties_keep_discovery_order(self):
        """Same score: storage order, then data, media, obb."""
        tree = {
            "Internal": android(obb={"net.osmand": {"files": {"itinerary.gpx": None}}}),
            "SD card": android(data={"net.osmand.plus": {"files": {"itinerary.gpx": None}}}),
        }
        paths = [c.path for c in find_osmand_candidates(fake_device(tree)[0])]
        self.assertEqual(paths, ["Internal/Android/obb/net.osmand/files", "SD card/Android/data/net.osmand.plus/files"])

    def test_any_osmand_package(self):
        """Every package starting with net.osmand is checked, other apps are not."""
        tree = {
            "Internal": android(
                data={
                    "net.osmand.dev": {"files": {"itinerary.gpx": None}},
                    "org.other.app": {"files": USER_DATA},
                }
            )
        }
        list_folder, calls = fake_device(tree)
        candidates = find_osmand_candidates(list_folder)
        self.assertEqual([c.package for c in candidates], ["net.osmand.dev"])
        self.assertNotIn("Internal/Android/data/org.other.app/files", calls)

    def test_case_insensitive_markers(self):
        tree = {"Internal": android(media={"net.osmand": {"files": {"Tracks": {}, "Itinerary.GPX": None}}})}
        candidate = best_osmand_candidate(fake_device(tree)[0])
        self.assertEqual(candidate.markers, ("tracks", "itinerary.gpx"))

    def test_storage_exposed_at_device_root(self):
        """A mount point may show the storage content directly (Android at the root)."""
        tree = android(media={"net.osmand.plus": {"files": USER_DATA}})
        tree["DCIM"] = {}
        candidate = best_osmand_candidate(fake_device(tree)[0])
        self.assertEqual(candidate.path, "Android/media/net.osmand.plus/files")

    def test_nothing_found(self):
        tree = {"Internal": {"DCIM": {}, "Download": {}}}
        self.assertEqual(find_osmand_candidates(fake_device(tree)[0]), [])
        self.assertIsNone(best_osmand_candidate(fake_device(tree)[0]))

    def test_unreadable_device(self):
        """Listing errors are ignored."""

        def broken(path):
            raise OSError("device disconnected")

        self.assertEqual(find_osmand_candidates(broken), [])

    def test_listing_count(self):
        """One storage, one OsmAnd package: root + 3 app dirs + 1 files folder."""
        tree = {"Internal": android(media={"net.osmand.plus": {"files": USER_DATA}})}
        list_folder, calls = fake_device(tree)
        find_osmand_candidates(list_folder)
        self.assertEqual(len(calls), 5)

    def test_local_filesystem(self):
        """Works on a mounted volume (macOS / MacDroid) with os.listdir."""
        with tempfile.TemporaryDirectory() as mount_point:
            files = Path(mount_point, "Internal", "Android", "media", "net.osmand.plus", "files")
            (files / "tracks" / "rec").mkdir(parents=True)
            (files / "itinerary.gpx").write_text("<gpx/>")
            candidate = best_osmand_candidate(lambda p: os.listdir(os.path.join(mount_point, p)))
            self.assertEqual(candidate.path, "Internal/Android/media/net.osmand.plus/files")
            self.assertEqual(candidate.markers, ("tracks", "itinerary.gpx"))


class TestSortByItineraryDate(unittest.TestCase):
    """With several candidates, the most recent itinerary.gpx comes first."""

    TREE = {
        "Internal": android(
            data={"net.osmand.plus": {"files": USER_DATA}},
            media={"net.osmand.plus": {"files": {"itinerary.gpx": None}}},
        ),
        "SD card": android(data={"net.osmand": {"files": {"Itinerary.gpx": None, "tracks": {}}}}),
    }
    DATA = "Internal/Android/data/net.osmand.plus/files"
    MEDIA = "Internal/Android/media/net.osmand.plus/files"
    SD = "SD card/Android/data/net.osmand/files"

    def test_most_recent_first(self):
        """Dates win over the number of markers."""
        dates = {
            f"{self.DATA}/itinerary.gpx": 1_700_000_000.0,  # 2023, all markers
            f"{self.MEDIA}/itinerary.gpx": 1_764_950_000.0,  # 2025, itinerary only
            f"{self.SD}/Itinerary.gpx": 1_730_000_000.0,  # 2024, actual file name case
        }
        candidates = find_osmand_candidates(fake_device(self.TREE)[0], dates.get)
        self.assertEqual([c.path for c in candidates], [self.MEDIA, self.SD, self.DATA])
        self.assertEqual(candidates[0].itinerary_modified, 1_764_950_000.0)

    def test_unknown_dates_come_last(self):
        """A candidate whose date cannot be read is put after the dated ones, by score."""
        dates = {f"{self.SD}/Itinerary.gpx": 1_730_000_000.0}
        candidates = find_osmand_candidates(fake_device(self.TREE)[0], dates.get)
        self.assertEqual([c.path for c in candidates], [self.SD, self.DATA, self.MEDIA])
        self.assertIsNone(candidates[1].itinerary_modified)

    def test_date_reader_errors_are_ignored(self):
        def broken(path):
            raise OSError("cannot stat")

        candidates = find_osmand_candidates(fake_device(self.TREE)[0], broken)
        # no date at all: sorted by score, as without date reader
        self.assertEqual([c.path for c in candidates], [self.DATA, self.SD, self.MEDIA])

    def test_single_candidate_no_date_read(self):
        """Dates are only read when they are needed to choose."""
        tree = {"Internal": android(media={"net.osmand.plus": {"files": USER_DATA}})}
        calls = []
        candidates = find_osmand_candidates(fake_device(tree)[0], lambda p: calls.append(p) or 1.0)
        self.assertEqual(len(candidates), 1)
        self.assertEqual(calls, [])
        self.assertIsNone(candidates[0].itinerary_modified)

    def test_local_filesystem_dates(self):
        """macOS / MacDroid: dates read with os.path.getmtime."""
        with tempfile.TemporaryDirectory() as mount_point:
            paths = {}
            for app_dir, mtime in (("data", 1_700_000_000), ("media", 1_764_950_000)):
                files = Path(mount_point, "Internal", "Android", app_dir, "net.osmand.plus", "files")
                files.mkdir(parents=True)
                itinerary = files / "itinerary.gpx"
                itinerary.write_text("<gpx/>")
                os.utime(itinerary, (mtime, mtime))
                paths[app_dir] = f"Internal/Android/{app_dir}/net.osmand.plus/files"
            candidates = find_osmand_candidates(
                lambda p: os.listdir(os.path.join(mount_point, p)),
                lambda p: os.path.getmtime(os.path.join(mount_point, p)),
            )
            self.assertEqual([c.path for c in candidates], [paths["media"], paths["data"]])


class TestDescribeCandidate(unittest.TestCase):
    def test_with_labels(self):
        candidate = OsmandCandidate("Internal/Android/media/net.osmand.plus/files", ("tracks", "avnotes"))
        labels = {"tracks": "traces", "avnotes": "notes AV"}
        self.assertEqual(
            describe_candidate(candidate, labels), "Internal/Android/media/net.osmand.plus/files  (traces, notes AV)"
        )

    def test_with_date(self):
        candidate = OsmandCandidate("a/files", ("itinerary.gpx",), itinerary_modified=1_764_950_000.0)
        expected_date = format_modification_time(1_764_950_000.0)
        self.assertTrue(expected_date.startswith("2025-12-0"))
        self.assertEqual(
            describe_candidate(candidate, {"itinerary.gpx": "itinéraire"}, "utilisé le"),
            f"a/files  (itinéraire)  - utilisé le {expected_date}",
        )

    def test_format_invalid_date(self):
        self.assertEqual(format_modification_time(None), "")
        self.assertEqual(format_modification_time(1e20), "")

    def test_missing_label_falls_back_to_marker(self):
        candidate = OsmandCandidate("a/files", ("tracks", "itinerary.gpx"))
        self.assertEqual(describe_candidate(candidate, {"tracks": "traces"}), "a/files  (traces, itinerary.gpx)")
        self.assertEqual(describe_candidate(candidate), "a/files  (tracks, itinerary.gpx)")


if __name__ == "__main__":
    unittest.main()
