#! python3  # noqa: E265

"""Plugin settings stored with QgsSettings. Needs QGIS."""

import unittest

from qgis.testing import start_app

start_app()

from OsmAnd_bridge.__about__ import __version__  # noqa: E402
from OsmAnd_bridge.toolbelt.preferences import PlgOptionsManager, PlgSettingsStructure  # noqa: E402


class TestPlgPreferences(unittest.TestCase):
    def tearDown(self):
        PlgOptionsManager.reset()

    def test_defaults(self):
        settings = PlgSettingsStructure()
        self.assertFalse(settings.debug_mode)
        self.assertFalse(settings.hide_unstable_warning_message)
        self.assertFalse(settings.hide_duration_message)
        self.assertTrue(settings.import_track_points)
        self.assertEqual(settings.version, __version__)

    def test_set_and_get(self):
        self.assertTrue(PlgOptionsManager.set_value_from_key("hide_duration_message", True))
        self.assertTrue(PlgOptionsManager.get_value_from_key("hide_duration_message", exp_type=bool))
        self.assertTrue(PlgOptionsManager.get_plg_settings().hide_duration_message)

    def test_reset(self):
        PlgOptionsManager.set_value_from_key("hide_unstable_warning_message", True)
        PlgOptionsManager.reset()
        self.assertFalse(PlgOptionsManager.get_plg_settings().hide_unstable_warning_message)

    def test_remove_obsolete_settings(self):
        """The comtypes_* settings of former versions are removed from the profile."""
        from qgis.core import QgsSettings

        from OsmAnd_bridge.__about__ import __title__

        settings = QgsSettings()
        settings.setValue(f"{__title__}/comtypes_pip_ran", True)
        PlgOptionsManager.remove_obsolete_settings()
        self.assertFalse(QgsSettings().contains(f"{__title__}/comtypes_pip_ran"))
        self.assertFalse(hasattr(PlgSettingsStructure(), "comtypes_pip_ran"))

    def test_bad_key(self):
        self.assertFalse(PlgOptionsManager.set_value_from_key("does_not_exist", True))
        self.assertIsNone(PlgOptionsManager.get_value_from_key("does_not_exist"))


if __name__ == "__main__":
    unittest.main()
