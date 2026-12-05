# CHANGELOG

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

`qgis-plugin-ci` reads this file to fill the `changelog` of `metadata.txt` when packaging: add a `## X.Y.Z - YYYY-MM-DD` section before tagging a release.

<!--

Unreleased

## version_tag - YYYY-MM-DD

### Added

### Changed

### Removed

-->

## Unreleased

### Changed

- Project restructured following the Oslandia QGIS plugin template: plugin code in the `OsmAnd_bridge/` package (`gui/`, `core/`, `toolbelt/`, `resources/`)
- Settings are stored with QgsSettings instead of `settings.json`, so they are kept across plugin updates
- New settings page in the QGIS options dialog (Plugins menu > OsmAnd bridge > Settings)
- Tooling: ruff and pre-commit, unit tests with pytest, packaging with qgis-plugin-ci, GitLab CI jobs
- Search of the OsmAnd folder on the device: same logic on Linux, Windows and macOS; every `net.osmand*` app folder under Android/data, media and obb is checked, and the one holding the most user data (tracks, favorites, AV notes, itinerary) is used
- A device folder is taken as OsmAnd's data folder only if it holds `itinerary.gpx`, which OsmAnd writes there at every start-up
- When several OsmAnd folders are found, they are sorted by the modification date of their `itinerary.gpx` (rewritten by OsmAnd at every start-up): the most recently used folder comes first and is preselected; the date is shown in the list
- When several OsmAnd folders are found on the device, a list shows each path and what it holds, the best one preselected, so the user picks the folder to import from

### Fixed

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
