#! python3  # noqa: E265

"""Search of the OsmAnd data folder on a device (no QGIS needed).

Devices are faked with a nested dict: a dict is a folder, None is a file.
"""

import os
import tempfile
import unittest
from pathlib import Path

from OsmAnd_bridge.core.osmand_locator import (
    best_osmand_candidate,
    find_osmand_candidates,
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

    def test_best_score_wins_over_order(self):
        """Old leftovers in Android/data lose against the folder actually used."""
        tree = {
            "Internal": android(
                data={"net.osmand": {"files": {"favorites": {}, "voice": {}}}},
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
            "Internal": android(obb={"net.osmand": {"files": {"tracks": {}}}}),
            "SD card": android(data={"net.osmand.plus": {"files": {"tracks": {}}}}),
        }
        paths = [c.path for c in find_osmand_candidates(fake_device(tree)[0])]
        self.assertEqual(paths, ["Internal/Android/obb/net.osmand/files", "SD card/Android/data/net.osmand.plus/files"])

    def test_any_osmand_package(self):
        """Every package starting with net.osmand is checked, other apps are not."""
        tree = {
            "Internal": android(
                data={
                    "net.osmand.dev": {"files": {"tracks": {}}},
                    "org.other.app": {"files": USER_DATA},
                }
            )
        }
        list_folder, calls = fake_device(tree)
        candidates = find_osmand_candidates(list_folder)
        self.assertEqual([c.package for c in candidates], ["net.osmand.dev"])
        self.assertNotIn("Internal/Android/data/org.other.app/files", calls)

    def test_case_insensitive_markers(self):
        tree = {"Internal": android(media={"net.osmand": {"files": {"Tracks": {}, "Favorites": {}}}})}
        candidate = best_osmand_candidate(fake_device(tree)[0])
        self.assertEqual(candidate.markers, ("tracks", "favorites"))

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


if __name__ == "__main__":
    unittest.main()
