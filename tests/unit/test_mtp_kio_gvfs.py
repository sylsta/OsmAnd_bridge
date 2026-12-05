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

    def test_invalid(self):
        for value in ("", "garbage", "Sat Dec x 16:55:00 2026", "Sat Dec 5"):
            self.assertIsNone(mtp._parse_qt_text_date(value), value)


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
