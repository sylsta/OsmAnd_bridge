#! python3  # noqa: E265

"""OsmAnd folder on a phone, listed without copying (no QGIS needed)."""

import shutil
import tempfile
import unittest
from pathlib import Path

from OsmAnd_bridge.core.device_source import DeviceSource, tracks_from_listing

DIR_OSMAND_FILES = Path(__file__).parents[1] / "fixtures" / "osmand_files"


class FakeClient:
    """MTP client reading a local folder as if it were the phone."""

    def __init__(self, calls: list):
        self.calls = calls
        calls.append("open")

    def copy_from_device_to_exact(self, device, src_path, dst_exact):
        self.calls.append(("copy", device, src_path))
        Path(dst_exact).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src_path.replace("PHONE", str(DIR_OSMAND_FILES)), dst_exact)

    def close(self):
        self.calls.append("close")


class TestTracksFromListing(unittest.TestCase):
    def test_order_and_filter(self):
        listing = [
            ("Hiking/b.gpx", 10, 1_700_000_000.0),
            ("rec/2026-12/2026-12-05_16-55_Sat.GPX", None, None),
            ("rec/a.gpx", 20, 1_600_000_000.0),
            ("notes.txt", 1, 1.0),
            (".trash/c.gpx", 1, 1.0),
            ("A/.hidden.gpx", 1, 1.0),
            ("recorded/d.gpx", 1, 1.0),
        ]
        tracks = tracks_from_listing(listing)
        self.assertEqual(
            [t.relative_path for t in tracks],
            ["rec/2026-12/2026-12-05_16-55_Sat.GPX", "rec/a.gpx", "Hiking/b.gpx", "recorded/d.gpx"],
        )
        # unknown size and date
        self.assertEqual((tracks[0].size, tracks[0].modified), (-1, 0.0))
        self.assertEqual((tracks[1].size, tracks[1].modified), (20, 1_600_000_000.0))
        self.assertTrue(tracks[0].recorded)
        self.assertFalse(tracks[2].recorded)


class TestDeviceSource(unittest.TestCase):
    def test_session(self):
        """The client is created, used and closed inside the session, between thread_init and thread_done."""
        calls = []
        source = DeviceSource(
            device="Phone",
            root="PHONE/",
            local_root="unused",
            client_factory=lambda: FakeClient(calls),
            thread_init=lambda: calls.append("thread_init"),
            thread_done=lambda: calls.append("thread_done"),
        )
        self.assertEqual(source.device_path("tracks/rec/a.gpx"), "PHONE/tracks/rec/a.gpx")
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp, "tracks", "rec", "x.gpx")
            with source.session() as fetch:
                fetch("tracks/rec/2024-03-14_15-36_Thu.gpx", str(destination))
            self.assertTrue(destination.is_file())
        self.assertEqual(
            calls,
            [
                "thread_init",
                "open",
                ("copy", "Phone", "PHONE/tracks/rec/2024-03-14_15-36_Thu.gpx"),
                "close",
                "thread_done",
            ],
        )

    def test_session_error(self):
        """The thread is released even when the phone cannot be opened."""
        calls = []

        def broken():
            raise RuntimeError("no device")

        source = DeviceSource(
            "Phone", "PHONE", "unused", client_factory=broken, thread_done=lambda: calls.append("done")
        )
        with self.assertRaises(RuntimeError):
            with source.session():
                pass
        self.assertEqual(calls, ["done"])


if __name__ == "__main__":
    unittest.main()
