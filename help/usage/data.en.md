# Imported data

## Recorded tracks

The table lists the GPX files recorded by OsmAnd in `tracks/rec/`, including its monthly sub-folders
(`tracks/rec/2026-12/…`) created when OsmAnd is set to store tracks by month. For each track it shows
the file name (with its sub-folder), its size and its last modification date. All tracks are selected
by default.

Each GPX file can hold several kinds of features. A layer is created for each kind that is not empty:

| GPX content | Layer name | Group |
|---|---|---|
| Waypoints | `<file>_waypoints` | Waypoints |
| Routes | `<file>_routes` | Routes |
| Tracks | `<file>_tracks` | Tracks |
| Route points | `<file>_route_points` | Route points |
| Track points | `<file>_track_points` | Track points |

## Favorites

The **Favorites** box is available when the `favorites/` folder holds favorites files. Recent OsmAnd
versions save one file per favorites group:

- `favorites.gpx`: favorites without a group;
- `favorites-<group>.gpx`: one file per group, e.g. `favorites-Restaurants.gpx`;
- `favourites.gpx`: older name, still read.

Every file is imported into its own layers (e.g. `favorites-Restaurants_waypoints`), all in the
**Favorites** group.

## Itinerary

`itinerary.gpx` holds the OsmAnd **map markers**. Its layers go to the **Itinerary** group. OsmAnd
rewrites this file at every start, so it is often empty: nothing is created in that case.

## Audio, video and photo notes

The **AVnotes** box is available when `avnotes/` holds media files. The file types recognised by
OsmAnd are imported:

| Type | Extensions | Layer |
|---|---|---|
| Audio | `3gp`, `3gpp`, `3ga`, `mp3`, `m4a`, `aac`, `wav`, `ogg`, `oga`, `opus`, `amr` | Audio notes |
| Video | `mp4`, `m4v`, `mov`, `avi`, `mkv`, `webm` | Video notes |
| Photo | `jpg`, `jpeg`, `png`, `gif`, `webp`, `bmp`, `heic`, `heif`, `svg`, `tif`, `tiff` | Picture notes |

### Location of a note

OsmAnd does not store the location inside the media file: it encodes it in the **file name**, as an
OpenStreetMap short link (8 characters followed by `--`, about 1 to 2 m precision). Both naming
schemes used by OsmAnd are read:

| Scheme | Example |
|---|---|
| Current: `<Type>_<date>_<short link>[_<n>].<ext>` | `Photo_2026-12-05_16-55-00_xVygQgkE--.jpg` |
| Former: `<short link>.<n>.<ext>` | `xVygQgkE--.1.jpg` |

A description added in OsmAnd in front of the name is recognised too, e.g.
`Mon rond-point xVygQgkE--.1.jpg`. It is stored in the `description` field; the date of the note
(current scheme only) is stored in the `date` field.

!!! note "Notes without location"
    A note taken without GPS fix has no short link in its name (e.g. `Audio_2026-12-05_16-55-00.3gp`).
    It cannot be placed on the map: it is not imported, and a warning lists such files.

The media files are copied into the `avnotes/` sub-folder of the destination folder.
