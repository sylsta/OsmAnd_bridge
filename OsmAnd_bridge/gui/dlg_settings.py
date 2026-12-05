#! python3  # noqa: E265

"""Plugin settings page, shown in the QGIS options dialog (Settings > Options)."""

# PyQGIS
from qgis.gui import QgsOptionsPageWidget, QgsOptionsWidgetFactory
from qgis.PyQt.QtCore import QCoreApplication, QUrl
from qgis.PyQt.QtGui import QDesktopServices, QIcon
from qgis.PyQt.QtWidgets import (
    QCheckBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)

# project
from ..__about__ import __icon_path__, __title__, __uri_homepage__, __uri_tracker__, __version__
from ..toolbelt import PlgOptionsManager


def tr(message: str) -> str:
    """Translate a string in the plugin settings page context."""
    return QCoreApplication.translate("ConfigOptionsPage", message)


class ConfigOptionsPage(QgsOptionsPageWidget):
    """Settings form embedded into QGIS options."""

    def __init__(self, parent=None):
        """Constructor."""
        super().__init__(parent)
        self.setObjectName(f"mOptionsPage{__title__}")

        layout = QVBoxLayout(self)

        # header
        header = QLabel(f"<h3>{__title__} {__version__}</h3>")
        layout.addWidget(header)

        # messages
        grp_messages = QGroupBox(tr("Warning messages"))
        lyt_messages = QVBoxLayout(grp_messages)
        self.opt_show_unstable_warning = QCheckBox(tr("Warn that MTP access may be unstable"))
        self.opt_show_duration_warning = QCheckBox(tr("Warn that copying from the device may take a while"))
        lyt_messages.addWidget(self.opt_show_unstable_warning)
        lyt_messages.addWidget(self.opt_show_duration_warning)
        layout.addWidget(grp_messages)

        # miscellaneous
        grp_misc = QGroupBox(tr("Miscellaneous"))
        lyt_misc = QVBoxLayout(grp_misc)
        self.opt_debug = QCheckBox(tr("Debug mode (attach to a PyCharm remote debugger, port 53100)"))
        self.opt_debug.setToolTip(tr("Takes effect the next time the plugin is loaded."))
        lyt_misc.addWidget(self.opt_debug)
        layout.addWidget(grp_misc)

        # buttons
        lyt_buttons = QHBoxLayout()
        self.btn_reset = QPushButton(tr("Reset settings to factory defaults"))
        self.btn_reset.clicked.connect(self.reset_settings)
        self.btn_report = QPushButton(tr("Report an issue"))
        self.btn_report.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(__uri_tracker__)))
        self.btn_homepage = QPushButton(tr("Homepage"))
        self.btn_homepage.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(__uri_homepage__)))
        for btn in (self.btn_reset, self.btn_report, self.btn_homepage):
            lyt_buttons.addWidget(btn)
        lyt_buttons.addStretch()
        layout.addLayout(lyt_buttons)
        layout.addStretch()

        self.load_settings()

    def load_settings(self) -> None:
        """Load options from QgsSettings into the UI form."""
        settings = PlgOptionsManager.get_plg_settings()
        self.opt_show_unstable_warning.setChecked(not settings.hide_unstable_warning_message)
        self.opt_show_duration_warning.setChecked(not settings.hide_duration_message)
        self.opt_debug.setChecked(settings.debug_mode)

    def apply(self) -> None:
        """Called by QGIS when the options dialog is validated."""
        settings = PlgOptionsManager.get_plg_settings()
        settings.hide_unstable_warning_message = not self.opt_show_unstable_warning.isChecked()
        settings.hide_duration_message = not self.opt_show_duration_warning.isChecked()
        settings.debug_mode = self.opt_debug.isChecked()
        settings.version = __version__
        PlgOptionsManager.save_from_object(settings)

    def reset_settings(self) -> None:
        """Reset settings to default values."""
        PlgOptionsManager.reset()
        self.load_settings()


class PlgOptionsFactory(QgsOptionsWidgetFactory):
    """Factory for the plugin settings page."""

    def __init__(self):
        """Constructor."""
        super().__init__()

    def icon(self) -> QIcon:
        """Icon of the settings page."""
        return QIcon(str(__icon_path__))

    def createWidget(self, parent) -> ConfigOptionsPage:  # noqa: N802
        """Create the settings page."""
        return ConfigOptionsPage(parent)

    def title(self) -> str:
        """Title of the settings page."""
        return __title__

    def helpId(self) -> str:  # noqa: N802
        """Help URL of the settings page."""
        return __uri_homepage__
