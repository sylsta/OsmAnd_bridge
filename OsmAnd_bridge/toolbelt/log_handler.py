#! python3  # noqa: E265

"""Centralized logging: QGIS message log panel + optional message bar."""

# standard
import logging

# PyQGIS
from qgis.core import Qgis, QgsMessageLog
from qgis.utils import iface

# package
from ..__about__ import __title__


class PlgLogger(logging.Handler):
    """Python logging handler supercharged with QGIS useful methods."""

    @staticmethod
    def log(
        message: str,
        application: str = __title__,
        log_level: int = 0,
        push: bool = False,
        duration: int = -1,
    ) -> None:
        """Send messages to the QGIS log panel and, optionally, to the message bar.

        :param message: message to display
        :type message: str
        :param application: name of the log panel tab, defaults to the plugin title
        :type application: str
        :param log_level: 0 = info, 1 = warning, 2 = critical, 3 = success, 4 = none.
            A Qgis.MessageLevel value is also accepted.
        :type log_level: int
        :param push: also show the message in the QGIS message bar
        :type push: bool
        :param duration: message bar display time in seconds; -1 (default) lets
            QGIS choose according to the level, 0 keeps the message until closed
        :type duration: int

        :Example:

        .. code-block:: python

            log_hdlr.PlgLogger.log(message="Plugin loaded - INFO")
            log_hdlr.PlgLogger.log(message="Plugin loaded - WARNING", log_level=1, push=True)
        """
        level = _to_qgis_level(log_level)

        QgsMessageLog.logMessage(message=message, tag=application, notifyUser=push, level=level)

        if not push or iface is None:
            return

        iface.messageBar().pushMessage(title=application, text=message, level=level, duration=duration)

    @staticmethod
    def clear_message_bar() -> None:
        """Remove every widget from the QGIS message bar."""
        if iface is not None:
            iface.messageBar().clearWidgets()


# Mapping between plain integers and Qgis.MessageLevel.
# Qgis.Info and friends are the names used everywhere in this plugin and work
# with both QGIS 3 (Qt5) and QGIS 4 (Qt6).
_LEVELS = {
    0: Qgis.Info,
    1: Qgis.Warning,
    2: Qgis.Critical,
    3: Qgis.Success,
}


def _to_qgis_level(log_level):
    """Return a Qgis.MessageLevel from an int or a Qgis.MessageLevel."""
    if isinstance(log_level, int) and not isinstance(log_level, bool) and log_level in _LEVELS:
        return _LEVELS[log_level]
    return log_level
