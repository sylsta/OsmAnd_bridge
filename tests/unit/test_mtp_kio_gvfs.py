#! python3  # noqa: E265

"""Modification time reading of the Linux MTP backend (no device, no QGIS needed).

kioclient5 and gio are replaced by canned outputs.
"""

import subprocess
import time
import unittest
from unittest import mock

from OsmAnd_bridge.extra_packages.mtp_access_kio_gvfs import mtp_access_kio_gvfs as mtp

KIO_STAT_OUTPUT = """NAME                  itinerary.gpx
SIZE                  1234
FILE_TYPE             0100000
ACCESS                0644
MODIFICATION_TIME     Sat Dec 5 16:55:00 2026
"""

GIO_INFO_OUTPUT = """attributes:
  time::modified: 1764950100
"""


def completed(stdout: str, returncode: int = 0):
    return subprocess.CompletedProcess(args=[], returncode=returncode, stdout=stdout, stderr="")


def client(backend: str):
    """MTPClient without running backend detection."""
    instance = mtp.MTPClient.__new__(mtp.MTPClient)
    instance.backend = backend
    return instance


class TestQtTextDate(unittest.TestCase):
    def test_parse(self):
        expected = time.mktime((2026, 12, 5, 16, 55, 0, 0, 0, -1))
        self.assertEqual(mtp._parse_qt_text_date("Sat Dec 5 16:55:00 2026"), expected)
        self.assertEqual(mtp._parse_qt_text_date("Sat Dec 5 16:55:00 2026 GMT"), expected)

    def test_iso(self):
        expected = time.mktime((2026, 12, 5, 16, 55, 0, 0, 0, -1))
        self.assertEqual(mtp._parse_qt_text_date("2026-12-05T16:55:00"), expected)
        self.assertEqual(mtp._parse_qt_text_date("2026-12-05 16:55:00"), expected)

    def test_localized_names_not_parsed(self):
        """Qt 5 localizes Qt::TextDate names: kioclient5 must run with LC_TIME=C (see below)."""
        self.assertIsNone(mtp._parse_qt_text_date("sam. déc. 5 16:55:00 2026"))

    def test_invalid(self):
        for value in ("", "garbage", "Sat Dec x 16:55:00 2026", "Sat Dec 5"):
            self.assertIsNone(mtp._parse_qt_text_date(value), value)


class TestKioStatEnvironment(unittest.TestCase):
    def test_lc_time(self):
        with mock.patch.dict(mtp.os.environ, {"LANG": "fr_FR.UTF-8", "LC_TIME": "fr_FR.UTF-8"}, clear=True):
            env = mtp._kio_stat_env()
        self.assertEqual(env["LC_TIME"], "C")
        self.assertEqual(env["LANG"], "fr_FR.UTF-8")  # encoding of the paths kept

    def test_lc_all(self):
        """LC_ALL would override LC_TIME: it is moved to LANG."""
        with mock.patch.dict(mtp.os.environ, {"LC_ALL": "fr_FR.UTF-8", "LANG": "en_US.UTF-8"}, clear=True):
            env = mtp._kio_stat_env()
        self.assertNotIn("LC_ALL", env)
        self.assertEqual(env["LANG"], "fr_FR.UTF-8")
        self.assertEqual(env["LC_TIME"], "C")

    def test_stat_uses_environment(self):
        with mock.patch.object(mtp.subprocess, "run", return_value=completed(KIO_STAT_OUTPUT)) as run:
            client("kio").get_modification_time("Smini", "Internal/itinerary.gpx")
        self.assertEqual(run.call_args.kwargs["env"]["LC_TIME"], "C")


class TestWalkFiles(unittest.TestCase):
    def test_kio(self):
        """Folders are visited, hidden entries skipped, size and date read from kioclient5 stat."""
        listings = {
            "mtp:/Smini/Internal/tracks": "rec\n.trash\nimported.gpx\n",
            "mtp:/Smini/Internal/tracks/rec": "2026-12-05_15-05_Sat.gpx\n",
        }
        stats = {
            "mtp:/Smini/Internal/tracks/rec": "NAME rec\nFILE_TYPE             0040000\n",
            "mtp:/Smini/Internal/tracks/imported.gpx": "SIZE 2048\nFILE_TYPE 0100000\n",
            "mtp:/Smini/Internal/tracks/rec/2026-12-05_15-05_Sat.gpx": (
                "SIZE                  7123\nFILE_TYPE             0100000\n"
                "MODIFICATION_TIME     Sat Dec 5 15:06:24 2026\n"
            ),
        }

        def run(args, **kwargs):
            if args[1] == "ls":
                return completed(listings.get(args[2].rstrip("/"), ""))
            return completed(stats[args[2]])

        with mock.patch.object(mtp.subprocess, "run", side_effect=run):
            files = client("kio").walk_files("Smini", "Internal/tracks")
        self.assertEqual(
            sorted(files),
            [
                ("imported.gpx", 2048, None),
                ("rec/2026-12-05_15-05_Sat.gpx", 7123, time.mktime((2026, 12, 5, 15, 6, 24, 0, 0, -1))),
            ],
        )


class TestGetModificationTime(unittest.TestCase):
    def test_kio(self):
        with mock.patch.object(mtp.subprocess, "run", return_value=completed(KIO_STAT_OUTPUT)) as run:
            value = client("kio").get_modification_time("Smini", "Internal/itinerary.gpx")
        self.assertEqual(value, time.mktime((2026, 12, 5, 16, 55, 0, 0, 0, -1)))
        self.assertEqual(run.call_args[0][0], ["kioclient5", "stat", "mtp:/Smini/Internal/itinerary.gpx"])

    def test_kio_error(self):
        with mock.patch.object(mtp.subprocess, "run", return_value=completed("", returncode=1)):
            self.assertIsNone(client("kio").get_modification_time("Smini", "missing.gpx"))

    def test_gio_uri(self):
        with mock.patch.object(mtp.subprocess, "run", return_value=completed(GIO_INFO_OUTPUT)) as run:
            value = client("gvfs").get_modification_time("mtp://Pixel/", "Internal/itinerary.gpx")
        self.assertEqual(value, 1764950100.0)
        self.assertEqual(
            run.call_args[0][0], ["gio", "info", "-a", "time::modified", "mtp://Pixel/Internal/itinerary.gpx"]
        )

    def test_fuse_mount(self):
        import os
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as mount_point:
            itinerary = Path(mount_point, "itinerary.gpx")
            itinerary.write_text("<gpx/>")
            os.utime(itinerary, (1_764_950_100, 1_764_950_100))
            self.assertEqual(client("gvfs").get_modification_time(mount_point, "itinerary.gpx"), 1_764_950_100)
            self.assertIsNone(client("gvfs").get_modification_time(mount_point, "missing.gpx"))


if __name__ == "__main__":
    unittest.main()
