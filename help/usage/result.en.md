# Result in QGIS

## Files created

```
<destination folder>/
├── YYYYMMDD-HHhMMmSSs_OsmAnd_bridge.gpkg   ← all imported layers
└── avnotes/                                ← copy of the audio, video and photo notes
```

- Each import creates a new **GeoPackage**, named after the date and time of the import.
- The layers are added to the current project, which is **not saved**: save it when you want. If you
  close the project or open another one during the import, the import is cancelled and nothing is added
  to the new project; the data already written stay in the GeoPackage.
- If the project is empty, its coordinate reference system is set to **WGS 84 (EPSG:4326)**, the one
  of OsmAnd data. The CRS of a project that already has layers is not changed: QGIS reprojects the
  imported layers on the fly.

## Layers and groups

```
📁 Map background
   └── OpenStreetMap
📁 Audiovisual notes
   ├── Audio notes
   ├── Video notes
   └── Picture notes
📁 Favorites
   ├── favorites_waypoints
   └── favorites-Restaurants_waypoints
📁 Itinerary
📁 Tracks
   ├── 2026-12-05_16-55_Sat_tracks
   └── …
📁 Track points
📁 Waypoints
```

- Only non-empty layers are created.
- Groups that already exist in the project are reused, even if you moved them inside another group:
  a second import adds its layers to the same groups. Group names follow the language of QGIS.
- If the project had no layers, the map is zoomed on the imported data. Otherwise the final message
  offers a **Zoom to the imported data** button: the map does not move while you work.
- Tracks, favorites and map markers keep the colour chosen in OsmAnd, and tracks their width (see
  [Imported data](data.md)).

## Audio, video and photo notes

Each note layer has these fields:

| Field | Content |
|---|---|
| `full_path` | Absolute path of the copied media file |
| `relative_path` | Path relative to the destination folder (`./avnotes/…`) |
| `filename` | File name |
| `type` | `audio`, `video` or `picture` |
| `x`, `y` | Longitude and latitude (WGS 84) |
| `description` | Description added in OsmAnd, if any |
| `date` | Date and time of the note, if written in the file name |

The layers have:

- **symbols** for each type (speaker, video camera, camera);
- an **Open file** action (attribute table, map or identify results) that opens the media file with
  the default application of your system;
- for photos, a **map tip** that shows the photo when the mouse hovers over a point. Turn map tips on
  with **View → Show Map Tips**.

The **Open file** action and the photo map tip look for the file next to the GeoPackage
(`relative_path`): they still work when the destination folder is moved or copied to another computer,
as long as the GeoPackage and `avnotes/` stay together.

## OpenStreetMap background

If an Internet connection is available, an OpenStreetMap tile layer is added to the **Map background**
group, unless the project already has one. Without connection, a warning is shown and the import goes
on.
