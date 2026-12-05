#! python3  # noqa: E265

"""Message box whose display can be permanently disabled by the user."""

# PyQGIS
from qgis.PyQt.QtCore import QCoreApplication, Qt
from qgis.PyQt.QtWidgets import QCheckBox, QMessageBox

# package
from .preferences import PlgOptionsManager


def msgbox_setting(setting_name: str, title: str, message: str, yes_no: bool = False) -> bool:
    """Show a message box with a "Don't show this message again" checkbox.

    The checkbox state is stored in the plugin settings under ``setting_name``.
    Compatible Qt5 (PyQt5) and Qt6 (PyQt6) — Qt6 is tried first.

    :param setting_name: settings key used to store the "don't show again" choice
        (must be a field of PlgSettingsStructure)
    :param title: message box title
    :param message: message box body (may contain HTML)
    :param yes_no: if True shows Yes/No buttons; otherwise a single Ok button
    :return: True if the user clicked Ok or Yes (or if the message is hidden), False otherwise
    """
    if PlgOptionsManager.get_value_from_key(setting_name, default=False, exp_type=bool):
        return True

    message_box = QMessageBox()
    message_box.setWindowTitle(title)

    try:  # Qt6
        message_box.setTextFormat(Qt.TextFormat.RichText)
    except AttributeError:  # Qt5
        message_box.setTextFormat(Qt.RichText)

    message_box.setText(message)

    if yes_no:
        try:  # Qt6
            message_box.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        except AttributeError:  # Qt5
            message_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
    else:
        try:  # Qt6
            message_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        except AttributeError:  # Qt5
            message_box.setStandardButtons(QMessageBox.Ok)

    # "OsmAndBridge" translation context: the string already exists in the .ts files
    checkbox = QCheckBox(QCoreApplication.translate("OsmAndBridge", "Don't show this message again"))
    layout = message_box.layout()
    layout.addWidget(checkbox, layout.rowCount(), 0, 1, layout.columnCount())

    message_box.exec()

    # exec() returns a plain int under PyQt6, which never equals a StandardButton
    # enum member: compare the clicked button instead (works with Qt5 and Qt6).
    clicked = message_box.standardButton(message_box.clickedButton())
    try:  # Qt6
        answer = clicked in (QMessageBox.StandardButton.Ok, QMessageBox.StandardButton.Yes)
    except AttributeError:  # Qt5
        answer = clicked in (QMessageBox.Ok, QMessageBox.Yes)

    PlgOptionsManager.set_value_from_key(setting_name, checkbox.isChecked())

    return answer
