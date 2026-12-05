# Imported data

## Tracks

The table lists every GPX file of the OsmAnd `tracks/` folder and of its sub-folders: first the tracks
recorded by OsmAnd in `tracks/rec/` (including monthly sub-folders such as `tracks/rec/2026-12/…`, created
when OsmAnd stores tracks by month), then the other tracks: routes planned with OsmAnd, imported tracks,
your own folders. For each track it shows its path in `tracks/` (e.g. `rec/2026-12/2026-12-05_16-55_Sat.gpx`
or `Hiking/Pic_Saint-Loup.gpx`), its size and its last modification date. Recorded tracks are selected by
default; select the other ones you want with <kbd>Ctrl</kbd>+click or <kbd>Shift</kbd>+click.

Tracks already imported into the current project are greyed out, with the tooltip *Already imported into
this project*, and are not selected by default: importing again from the same phone only selects the new
tracks. They can still be selected by hand.

Each GPX file can hold several kinds of features. A layer is created for each kind that is not empty:

| GPX content | Layer name | Group |
|---|---|---|
| Waypoints | `<file>_waypoints` | Waypoints |
| Routes | `<file>_routes` | Routes |
| Tracks | `<file>_tracks` | Tracks |
| Route points | `<file>_route_points` | Route points |
| Track points | `<file>_track_points` | Track points |

For a recorded track, the layers are named after the file (`2026-12-05_16-55_Sat_tracks`). For the other
tracks, the name also holds their folders (`Hiking_Pic_Saint-Loup_tracks`), so that two files with the same
name in different folders do not overwrite each other; if a name is already used, `_2`, `_3`… is added.

## Favorites

The **Favorites** box is available when the `favorites/` folder holds favorites files. Recent OsmAnd
versions save one file per favorites group:

- `favorites.gpx`: favorites without a group;
- `favorites-<group>.gpx`: one file per group, e.g. `favorites-Restaurants.gpx`;
- `favourites.gpx`: older name, still read.

Every file is imported into its own layers (e.g. `favorites-Restaurants_waypoints`), all in the
**Favorites** group.

If these favorites are already in the current project with the same content, the box is not ticked
(tooltip *Already imported into this project*). Favorites changed since are imported again.

## Itinerary

`itinerary.gpx` holds the OsmAnd **map markers**. Its layers go to the **Itinerary** group. OsmAnd
rewrites this file at every start, so it is often empty: nothing is created in that case.

If the same itinerary is already in the current project, the box is not ticked.

## OsmAnd data

OsmAnd stores its own data in the GPX files: speed of the track points, colour, icon and address of
favorites, colour and width of tracks… These values are kept in fields whose name starts with `osmand_`
(`osmand_speed`, `osmand_color`, `osmand_icon`, `osmand_address`…), even when they only appear far into the
file.

The colours and widths chosen in OsmAnd are used by the symbols: colour (`osmand_color`) of the tracks,
favorites and map markers, width (`osmand_width`) of the tracks. They are read on each track, or for the
whole GPX file when OsmAnd gives them there. Widths are converted to millimetres: thin 0.4, medium 0.8,
bold 1.4, custom width 0.15 mm per pixel. Features without colour or width keep the default style.

## Audio, video and photo notes

The **AV notes** box is available when `avnotes/` holds media files. The file types recognised by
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

AV notes already in the current project are not imported again: only the new ones are (the tooltip of the
box gives their number). When there is no new note, the box is not ticked.
