# Importing data

Open the import window with the **OsmAnd** icon of the toolbar, or **Plugins → OsmAnd bridge →
Import tracks, favorites, itinerary and AV notes**.

```
┌──────────────────────────────────────────────────────────┐
│  Import OsmAnd data from:   ◉ Device   ○ Local directory │
│  [ phone list ▾ ]  [↻]  [search]   or   [ folder … ]     │
│                                                          │
│  Select the track(s) you want to download:               │
│  ┌──────────────────────────────────────┐  [✓] [✗]       │
│  │ Name             │ Size  │ Modified  │                │
│  └──────────────────────────────────────┘                │
│  ☑ Import the track points (one point per GPS position)  │
│  Select the point feature(s) you want to download:       │
│  ☑ Favorites    ☑ Itinerary    ☑ AV notes                │
│                                                          │
│  Choose the destination folder on your computer:         │
│  [ …………………………………………………………… ]  [ … ]                  │
│                                        [Cancel]  [ OK ]  │
└──────────────────────────────────────────────────────────┘
```

**OK** becomes available when the source is valid, the destination folder exists and at least one
track is selected or one box is ticked.

## From a local folder

Choose **Local directory** and select the **OsmAnd data folder** copied on your computer: the folder
that holds `itinerary.gpx`, `tracks/`, `favorites/` and `avnotes/`. On the phone, it is usually
`Android/media/net.osmand.plus/files` (or `net.osmand` for the free version), in the internal storage
or on the SD card.

As soon as a valid folder is selected, the window lists the tracks (recorded ones selected) and ticks the boxes of the
data found.

## From the phone (MTP)

Choose **Device**. The first time, a warning reminds you that MTP access can be unstable and may, in
rare cases, make QGIS crash; tick **Don't show this message again** to hide it.

1. Pick your phone in the list. **↻** (*Refresh device list*) refreshes the list after plugging the phone.
2. Click the *Search for OsmAnd files* button. A second warning reminds you that copying can take several minutes.

### How the OsmAnd folder is found

OsmAnd keeps its data in a different place depending on the Android version, the OsmAnd version and
its *data storage folder* setting. The plugin therefore searches, on every storage of the phone
(internal storage, SD card), in the application folders:

```
Android/data/net.osmand*/files
Android/media/net.osmand*/files
Android/obb/net.osmand*/files
```

Every OsmAnd variant is recognised (`net.osmand`, `net.osmand.plus`…). A folder is kept only if it
holds `itinerary.gpx`: OsmAnd rewrites this file in its current data folder at every start, even
without any map marker.

If several OsmAnd folders are found (for instance after changing the storage folder in OsmAnd, or with
both OsmAnd and OsmAnd+ installed), a list shows each folder, what it holds and when it was last used
(date of its `itinerary.gpx`). The most recently used folder is preselected. Choose the folder to
import from, or cancel.

### Copy

On Linux and Windows, the plugin copies `favorites/` and `itinerary.gpx` from the phone to a temporary
folder, and only lists `tracks/` and `avnotes/`: the window shows the tracks of the phone, and only the
selected tracks and the located AV notes are copied, when the import runs. A track whose date the phone
does not give is copied at once to read it. On macOS, the phone mounted by MacDroid is read directly.

!!! warning "Be patient"
    MTP is slow, especially on Linux: searching the phone takes a while, and so does copying many photos
    or videos during the import. If the copy fails, copy the OsmAnd folder to your computer with your file
    manager and use **Local directory**.

## Running the import

Select the tracks to import (**Select All** and **Clear selection** buttons next to the table; the columns can be
sorted), tick the other data, choose the destination folder and click **OK**.

Under the table, **Import the track points** can be unticked to import only the track lines, without the
layers of the recorded positions (one point per GPS position, with time, elevation, speed…): the
GeoPackage and the project are smaller. The choice is remembered for the next imports.

The import runs in the background: QGIS stays usable. A progress bar in the message bar, and the task in
the status bar, show its progress. **Cancel** stops it after the file being imported; the layers already
imported are kept. One import runs at a time.

If a file cannot be imported, the import goes on with the other files. A final message lists the files
that failed; the QGIS log (**View → Panels → Log Messages**, tab *OsmAnd bridge*) gives the cause.

See [Imported data](data.md) for what is read from each file and [Result in QGIS](result.md) for what
is created.
