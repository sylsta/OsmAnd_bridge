#! python3  # noqa: E265

"""MTP access module loaded at first use, comtypes shipped with the plugin (no QGIS needed)."""

import re
import sys
import unittest
from unittest import mock

from OsmAnd_bridge.core import mtp_backend


class TestLoadMtpBackend(unittest.TestCase):
    def test_linux(self):
        backend = mtp_backend.load_mtp_backend("Linux")
        self.assertEqual(backend.client_class.__name__, "MTPClient")
        self.assertTrue(callable(backend.thread_init) and callable(backend.thread_done))
        backend.thread_init()  # nothing to do on Linux
        backend.thread_done()

    def test_no_module(self):
        """macOS reads the phone mounted by MacDroid as a folder: no MTP access module."""
        with self.assertRaises(ImportError):
            mtp_backend.load_mtp_backend("Darwin")

    def test_import_error_wrapped(self):
        """Any error raised while importing the module (e.g. a COM error) becomes an ImportError."""
        with mock.patch.object(mtp_backend.importlib, "import_module", side_effect=OSError("DLL not found")):
            with self.assertRaises(ImportError) as context:
                mtp_backend.load_mtp_backend("Linux")
        self.assertIn("DLL not found", str(context.exception))


class TestVendoredComtypes(unittest.TestCase):
    def setUp(self):
        self.path = list(sys.path)

    def tearDown(self):
        sys.path[:] = self.path

    def test_used_when_not_installed(self):
        with mock.patch.object(mtp_backend.importlib.util, "find_spec", return_value=None):
            mtp_backend.use_vendored_packages()
            mtp_backend.use_vendored_packages()  # only once
        self.assertEqual(sys.path.count(str(mtp_backend.VENDOR_DIR)), 1)
        self.assertEqual(sys.path[-1], str(mtp_backend.VENDOR_DIR))  # after the installed packages

    def test_installed_comes_first(self):
        with mock.patch.object(mtp_backend.importlib.util, "find_spec", return_value=object()):
            mtp_backend.use_vendored_packages()
        self.assertNotIn(str(mtp_backend.VENDOR_DIR), sys.path)

    def test_shipped_copy(self):
        """The shipped comtypes is complete, licensed, and the version in README.md is right."""
        package = mtp_backend.VENDOR_DIR / "comtypes"
        for name in ("__init__.py", "LICENSE.txt", "client/__init__.py", "tools/codegenerator/__init__.py"):
            self.assertTrue((package / name).is_file(), name)
        self.assertFalse((package / "test").exists())
        version = re.search(r'__version__ = "([^"]+)"', (package / "__init__.py").read_text()).group(1)
        self.assertIn(f"**Version**: {version}", (mtp_backend.VENDOR_DIR / "README.md").read_text())


if __name__ == "__main__":
    unittest.main()
