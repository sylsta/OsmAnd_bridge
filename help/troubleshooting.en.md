# Troubleshooting

## The OK button stays disabled

Check that:

- the source is valid: a phone has been searched, or the selected folder is the OsmAnd data folder;
- the destination folder exists;
- at least one track is selected, or one of **Favorites**, **Itinerary**, **AV notes** is ticked.

## No phone is found

- Check the USB cable, unlock the phone and choose **File transfer** in the USB notification.
- Click **↻** to refresh the list. Unplugging and plugging the phone back often helps.
- Turn off USB debugging (ADB) on the phone.
- Linux: check that the MTP service of your desktop is installed (see [Installation](install.md)).
- Windows: check that the phone appears in the File Explorer; the QGIS log (tab *OsmAnd bridge*) gives
  the cause of an access error.
- macOS: check that MacDroid is installed and sees the phone.

## OsmAnd files are not found on the phone

The plugin only keeps folders that hold `itinerary.gpx`; start OsmAnd once on the phone so that it
creates it. If OsmAnd uses a custom storage folder, or if the search still fails, copy the OsmAnd data
folder to your computer and use **Local directory**.

## Several OsmAnd folders are proposed

This happens after changing the storage folder in OsmAnd, or with OsmAnd and OsmAnd+ installed. The
date shown is the last time OsmAnd used the folder: the most recent one is usually the right one.

## QGIS looks frozen during the copy

MTP copies are slow, especially with videos. Wait until the end. If QGIS crashes, copy the OsmAnd
folder with your file manager and use **Local directory**.

## A file could not be imported

The import goes on with the other files and lists the failures at the end. The cause is written in the
QGIS log: **View → Panels → Log Messages**, tab *OsmAnd bridge*. Please attach it to your
[bug report](https://github.com/sylsta/OsmAnd_bridge/issues).

## An AV note is missing

Notes taken without GPS fix have no location in their file name and are not imported: they are listed
in a warning at the end of the import.

## The photo preview does not show

Turn map tips on (**View → Show Map Tips**) and check that the photo is still in the `avnotes/`
sub-folder of the destination folder: the `full_path` field gives its expected location.

## Hidden messages

**Plugins → OsmAnd bridge → Reset saved settings** shows again the messages you hid.

## Compatibility

| | Linux | Windows | macOS |
|---|---|---|---|
| QGIS 3.22 – 3.x | ✅ | ✅ | ✅ (MacDroid) |
| QGIS 4.x | ✅ | ✅ | ✅ (MacDroid) |

OsmAnd and OsmAnd+ on Android are supported; iOS is not.
