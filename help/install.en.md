# Installation

## Requirements

| Software | Version |
|---|---|
| QGIS | 3.22 or later (Qt5), or QGIS 4 (Qt6) |
| OsmAnd | OsmAnd or OsmAnd+ on Android |
| Operating system | Linux, Windows or macOS |

## Install the plugin

1. In QGIS, open **Plugins → Manage and Install Plugins…**.
2. In the **All** tab, search for **OsmAnd bridge**.
3. Click **Install Plugin**.

The plugin adds an OsmAnd icon to the toolbar and an **OsmAnd bridge** entry to the **Plugins** menu.

## Connecting the phone

Importing from a folder copied on your computer needs nothing more. To read the data straight from
the phone connected by USB (MTP protocol), check what your system needs:

=== "Linux"

    The plugin uses the MTP service of your desktop environment, detected automatically:

    - **KDE Plasma**: KIO (`kioclient5`), installed with Plasma;
    - **GNOME, Xfce, Cinnamon…**: gvfs (`gio`), with the gvfs MTP backend (package `gvfs-backends`
      on Debian and Ubuntu, `gvfs-mtp` on Fedora and Arch).

    Copying from the phone is slow over MTP: allow several minutes for a lot of data.

=== "Windows"

    The plugin uses the Windows Portable Devices API through the Python package **comtypes**, shipped
    with the plugin: there is nothing to install. If comtypes is already installed in the Python of
    QGIS, that version is used.

=== "macOS"

    Install [MacDroid](https://www.macdroid.app/) (the free version is enough). MacDroid mounts the
    phone as a disk: the plugin then reads the files directly, without copying them first. The
    plugin starts MacDroid if needed.

On the phone:

- unlock the screen;
- in the USB notification, choose **File transfer** (MTP);
- if USB debugging (ADB) is on and the phone is not found, turn it off.

## Updates and removal

Updates are offered by the QGIS plugin manager. To remove the plugin, use **Uninstall Plugin** in the
same window. Plugin settings are kept in your QGIS profile; use
[Reset saved settings](usage/settings.md) to clear them.
