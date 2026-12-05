# Quick start

This example imports everything from a phone connected by USB.

1. **Connect the phone**, unlock it and choose **File transfer** in the USB notification.
2. In QGIS, click the **OsmAnd** icon of the toolbar, or **Plugins → OsmAnd bridge → Import tracks,
   favorites, itinerary and AV notes**.
3. Choose **Device**. Read the warning about MTP access, then pick your phone in the list (the
   **↻** *Refresh device list* button refreshes the list).
4. Click the *Search for OsmAnd files* button next to the list. The plugin looks for the OsmAnd folder on the phone
   and copies the data. If it finds several OsmAnd folders, choose one in the list: the most recently
   used one is preselected.
5. In the window, the recorded tracks are selected (the other tracks of `tracks/` are listed too: select the
   ones you want) and the **Favorites**, **Itinerary** and **AV notes** boxes are ticked when such data
   exist. Untick what you do not want.
6. **Choose the destination folder** on your computer, then click **OK**.

At the end, the layers are in groups in the **Layers** panel, the map is zoomed on the imported data
and a message tells that the import is over.

!!! tip "Without connecting the phone"
    Copy the OsmAnd data folder to your computer (the folder that holds `itinerary.gpx`, `tracks/`,
    `favorites/` and `avnotes/`), choose **Local directory** in step 3 and select that folder.

Next: [how the import works](usage/import.md) and [what you get in QGIS](usage/result.md).
