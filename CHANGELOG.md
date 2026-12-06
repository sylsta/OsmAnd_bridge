# CHANGELOG

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

Before tagging a release, add a `## X.Y.Z - YYYY-MM-DD` section, then run `make changelog`: it copies this file, with the dates, into the `changelog` of `metadata.txt`, and the version and its date into `CITATION.cff`. Inside a section, write `Added:`, `Changed:`, `Fixed:`… lines, not `###` headings.

<!-- the documentation (help/changelog.*.md) includes this file between the two markers -->
<!-- --8<-- [start:changelog] -->
## 2.5.1 - 2026-12-06

Fixed:

- Version 2.5.0 was blocked by the security scan of plugins.qgis.org: the comtypes shipped for Windows contained an `exec()` call (Bandit B102), in a code path the plugin never uses. It is removed, and a unit test checks that the plugin contains no `exec()` nor `eval()`

## 2.5.0 - 2026-12-05

Added:

- Favorites and itinerary already in the current project with the same content (SHA-1 kept on the layers, property `osmand_bridge/source_sha1`) are not ticked by default; AV notes already in the project are not imported again, only the new ones (the box is unticked when there is none)
- Tracks already imported into the current project are greyed out in the tracks table (tooltip) and not selected by default. The imported layers keep the file they come from (layer custom property `osmand_bridge/source`); for projects made by former versions, recorded tracks are recognised by their layer names
- Tracks outside `tracks/rec/` (planned routes, imported tracks, user folders) are listed in the tracks table; recorded tracks stay selected by default. Their layer names start with their folders (`Hiking_Pic_Saint-Loup_tracks`), and a name already used in the same import gets `_2`, `_3`…
- OsmAnd data stored in the GPX `<extensions>` (speed, colour, icon, address…) are kept as `osmand_*` fields, even when they only appear late in the file: GDAL then reads a copy of the file with `xmlns:ogr` on its root element, since `GPX_USE_EXTENSIONS` alone creates the fields but leaves them empty
- Tracks, favorites and map markers keep the colour chosen in OsmAnd (`osmand_color`), and tracks their width (`osmand_width`: thin, medium, bold or 1 to 24 px, converted to millimetres), read on each track or for the whole GPX file (`<gpx><extensions>`, which GDAL does not read)
- "Import the track points" check box in the import window (ticked by default, remembered from one import to the next): unticked, only the track lines are imported, without the layers of the recorded positions

Changed:

- The project is no longer saved by the import (before and after it): the layers are added, the user saves the project when he wants
- The map is zoomed on the imported data only in a project that had no layers; otherwise the final message offers a "Zoom to the imported data" button
- The "Open file" action and the photo map tip of AV notes find the file next to the GeoPackage (`relative_path`): they still work after moving the destination folder
- Documentation rewritten and published on Read the Docs in 9 languages (English, Arabic, Chinese, French, Greek, Italian, Portuguese, Russian, Spanish), with a contributor guide; MkDocs pinned below 2
- The favorites layer tree group is named `Favorites` (translated, e.g. `Favoris`) instead of `favorites`; a `favorites` group from an earlier import is renamed
- The import runs in the background (QGIS task): QGIS stays usable, with a progress bar and a Cancel button; layers already imported are kept when cancelling
- On a phone (Linux and Windows), `tracks/` and `avnotes/` are only listed when searching it: the selected tracks and the located AV notes are copied during the import (only `favorites/` and `itinerary.gpx` are copied at once)
- The GeoPackage is created empty with GDAL, instead of with a temporary table removed at the end through a SpatiaLite processing algorithm
- Calls deprecated in QGIS (`writeAsVectorFormatV2`, `QgsRectangle.setMinimal`, `QVariant` field types…) replaced, with fallbacks for QGIS 3.22
- Tests of the import window, of the background import (folder and simulated phone) and of the OsmAnd colours
- The "Select all" and "Clear selection" buttons have icons of their own (check mark and cross), the same on every system
- "Select all" is greyed out when every track is selected, "Clear selection" when none is; a click in the tracks table selects the whole row

Fixed:

- KDE: the folder choosers of the import window had no "New folder" button, and "Open" did nothing once inside a folder: they now ask for folders only (`ShowDirsOnly`), so that KDE shows its folder chooser
- The folder choosers of the import window open in the last folder chosen in the plugin (or the home folder), no longer in the last folder chosen anywhere in QGIS: when that folder had been deleted, KDE showed its name in the "Name" field, and "Open" returned the missing folder
- GDAL 4 readiness: creating the GeoPackage gives the same error whether GDAL exceptions are enabled or not
- AV notes were not imported at all when the destination folder was the OsmAnd folder itself (each note was copied onto itself: `SameFileError`); a note file that cannot be copied no longer stops the other notes, and is listed with the files not imported
- Closing the project or opening another one during the (background) import overwrote the file of the first project with the second one: the import is now cancelled, and nothing is added to the new project
- The zoom on the imported data used their WGS 84 extent in the CRS of the map: wrong place for a project in another CRS (e.g. Lambert 93)
- Windows: comtypes is shipped with the plugin (`extra_packages/vendor`, version 1.5.0, MIT licence) instead of being installed with pip when the import window opens. This removes the installation prompt, the QGIS restart, and the endless "restart QGIS" message after a failed installation. The MTP access module is loaded at the first use of the device mode, no longer when QGIS starts; the WPD DLLs are found through `%SystemRoot%`
- KDE: the dates of the phone files were not read when KDE is not in English (kioclient5 writes localized month names): it now runs with `LC_TIME=C`. A track still without a date is copied to read it, so the date column is never empty

## 2.4.0 - 2026-10-04

Changed:

- Project restructured following the Oslandia QGIS plugin template: plugin code in the `OsmAnd_bridge/` package (`gui/`, `core/`, `toolbelt/`, `resources/`)
- Settings are stored with QgsSettings instead of `settings.json`, so they are kept across plugin updates
- New settings page in the QGIS options dialog (Plugins menu > OsmAnd bridge > Settings)
- Tooling: ruff and pre-commit, unit tests with pytest, packaging with qgis-plugin-ci, GitLab CI jobs
- Search of the OsmAnd folder on the device: same logic on Linux, Windows and macOS; every `net.osmand*` app folder under Android/data, media and obb is checked, and the one holding the most user data (tracks, favorites, AV notes, itinerary) is used
- A device folder is taken as OsmAnd's data folder only if it holds `itinerary.gpx`, which OsmAnd writes there at every start-up
- When several OsmAnd folders are found, they are sorted by the modification date of their `itinerary.gpx` (rewritten by OsmAnd at every start-up): the most recently used folder comes first and is preselected; the date is shown in the list
- When several OsmAnd folders are found on the device, a list shows each path and what it holds, the best one preselected, so the user picks the folder to import from

Fixed:

- Russian and Greek translations: waypoints and route points went to the same layer group
- Recorded tracks stored by OsmAnd in monthly sub-folders (`tracks/rec/2026-12/`) are listed and imported
- Track table: rows could get mixed up while filling it with sorting enabled; the size column is sorted by size
- The project CRS is set to WGS 84 only for an empty project, no longer forced on the user's project
- The plugin no longer changes the global QGIS map tip delay setting at start-up
- Photo map tips use a valid file URL (Windows paths, spaces in file names)
- MTP access on Linux with Python < 3.10 (postponed annotations); minimum QGIS version set to 3.22
- A file that cannot be imported no longer stops the import: the others are imported, failures are listed at the end and their cause is logged
- The MTP warning is shown when choosing the device mode, and only once; the device list is no longer built twice when switching mode
- Help menu entries enabled (online documentation, in French or English)
- Translations: layer and group names (Tracks, Waypoints, Audio notes, Favorites...) were never translated, their strings being in an empty context of the .ts files; messages built with f-strings could not be translated; the Greek translation was never loaded (`gr` instead of `el`)
- Translations completed for the settings page, the OsmAnd folder choice and the new messages, in the 8 languages; obsolete entries removed
- Layer tree groups (Tracks, favorites, Itinerary, Audiovisual notes, Map background...) already in the project are reused instead of being created again, even if empty or moved inside another group; the OpenStreetMap background is not added again if the project already has it
- AV notes: location read from the current OsmAnd file names (`Photo_<date>_<short link>.jpg`) and from names with a description, instead of wrong points in the ocean; notes without location are skipped with a warning; every media extension recognised by OsmAnd is imported; new `description` and `date` fields
- Favorites: every favorites file is imported (`favorites.gpx` and the `favorites-<group>.gpx` files written by recent OsmAnd versions, one per group), not only `favorites.gpx`
- Device search no longer picks the first OsmAnd folder found (e.g. old leftovers in Android/data, or a folder holding only voice files) instead of the one in use
- AV notes: wrong coordinates when a file name has no suffix after the short code, and wrong zoom level
- Track import progress bar is sized on the number of selected tracks
- Yes/Ok answers in message boxes are detected under Qt6

## 2.3.1 - 2026-05-20

- update metadata

## 2.3.0 - 2026-04-24

- MTP connection refactored and fixed under windows

## 2.1.0 - 2026-03-29

- QGIS4 compatible

## 2.0.0 - 2025-04-12

- direct connection to device with mtp under linux

## 1.0.0 - 2022-11-30

- first release
- fix bug with image maptips (2022-12-08)

## 0.3.0 - 2022-11-21

- import AV notes

## 0.2.0 - 2022-08-05

- major refactor

## 0.1.0 - 2022-06-14

- first commit :)
<!-- --8<-- [end:changelog] -->
