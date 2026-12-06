#! python3  # noqa: E265

"""Plugin settings, stored with QgsSettings (they survive plugin updates).

Replaces the former ``settings.json`` file which lived in the plugin directory
and was therefore lost on every update.
"""

# standard
from dataclasses import asdict, dataclass, fields

# PyQGIS
from qgis.core import QgsSettings

# package
from ..__about__ import __title__, __version__
from .log_handler import PlgLogger


@dataclass
class PlgSettingsStructure:
    """Plugin settings structure and default values."""

    # global
    debug_mode: bool = False
    version: str = __version__

    # import window: last choice of the "Import the track points" check box
    import_track_points: bool = True
    # import window: last folders chosen, where the folder choosers open (see
    # OsmAndBridgeImportDialog.start_folder): the plugin keeps its own, valid, start folders
    last_osmand_folder: str = ""
    last_destination_folder: str = ""

    # "don't show this message again" checkboxes
    hide_unstable_warning_message: bool = False
    hide_duration_message: bool = False


#: settings of former versions, removed from the QGIS profile when the plugin loads
#: (comtypes_*: state of the comtypes installation by pip, comtypes is now shipped)
OBSOLETE_KEYS = ("comtypes_ok", "comtypes_pip_ran")


class PlgOptionsManager:
    """Read and write plugin settings."""

    @staticmethod
    def get_plg_settings() -> PlgSettingsStructure:
        """Load and return plugin settings.

        :return: plugin settings
        :rtype: PlgSettingsStructure
        """
        settings = QgsSettings()
        settings.beginGroup(__title__)

        values = []
        for field in fields(PlgSettingsStructure):
            try:
                value = settings.value(field.name, field.default, type=field.type)
            except TypeError:
                value = settings.value(field.name, field.default)
            values.append(value)

        settings.endGroup()
        return PlgSettingsStructure(*values)

    @staticmethod
    def get_value_from_key(key: str, default=None, exp_type=None):
        """Load and return a single plugin setting.

        :param key: setting key (one of PlgSettingsStructure fields)
        :param default: default value when the setting is not set
        :param exp_type: expected type, to cast the stored value
        :return: the setting value, or None if the key does not exist
        """
        if not hasattr(PlgSettingsStructure, key):
            PlgLogger.log(message=f"Bad settings key: {key}", log_level=2)
            return None

        settings = QgsSettings()
        settings.beginGroup(__title__)
        try:
            if exp_type is not None:
                out_value = settings.value(key, default, type=exp_type)
            else:
                out_value = settings.value(key, default)
        except Exception as err:
            PlgLogger.log(message=f"Error reading setting {key}: {err}", log_level=2)
            out_value = None
        settings.endGroup()
        return out_value

    @classmethod
    def set_value_from_key(cls, key: str, value) -> bool:
        """Set a single plugin setting.

        :param key: setting key (one of PlgSettingsStructure fields)
        :param value: value to store
        :return: operation status
        :rtype: bool
        """
        if not hasattr(PlgSettingsStructure, key):
            PlgLogger.log(message=f"Bad settings key: {key}", log_level=2)
            return False

        settings = QgsSettings()
        settings.beginGroup(__title__)
        try:
            settings.setValue(key, value)
            out_value = True
        except Exception as err:
            PlgLogger.log(message=f"Error writing setting {key}: {err}", log_level=2)
            out_value = False
        settings.endGroup()
        return out_value

    @classmethod
    def save_from_object(cls, plugin_settings_obj: PlgSettingsStructure) -> None:
        """Save all settings from a PlgSettingsStructure instance.

        :param plugin_settings_obj: settings object
        :type plugin_settings_obj: PlgSettingsStructure
        """
        settings = QgsSettings()
        settings.beginGroup(__title__)
        for key, value in asdict(plugin_settings_obj).items():
            settings.setValue(key, value)
        settings.endGroup()

    @classmethod
    def reset(cls) -> None:
        """Restore default values for every setting."""
        cls.save_from_object(PlgSettingsStructure())

    @staticmethod
    def remove_obsolete_settings() -> None:
        """Remove from the QGIS profile the settings that the plugin no longer uses."""
        settings = QgsSettings()
        settings.beginGroup(__title__)
        for key in OBSOLETE_KEYS:
            if settings.contains(key):
                settings.remove(key)
        settings.endGroup()
