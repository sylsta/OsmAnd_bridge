---
hide:
  - navigation
---

# OsmAnd bridge

![OsmAnd bridge logo](assets/OsmAnd_logo.png){ align=right width=96 }

**OsmAnd bridge** is a QGIS plugin that brings into QGIS the data you collected in the field with
[OsmAnd](https://osmand.net/) on an Android phone: tracks (recorded, planned or imported), favorites, itinerary (map markers)
and audio, video and photo notes.

The plugin reads the data straight from the phone connected by USB, or from a copy of the OsmAnd
folder on your computer. Geographic data are saved in a single **GeoPackage** file; audio, video and
photo notes are copied in their original format and placed on the map.

[Get started](quickstart.md){ .md-button .md-button--primary }
[Install](install.md){ .md-button }

## What it imports

| OsmAnd data | Source in the OsmAnd folder | Result in QGIS |
|---|---|---|
| GPX tracks | `tracks/rec/` (recorded) and the other folders of `tracks/` (planned routes, imported tracks…) | Tracks, track points, waypoints… |
| Favorites | `favorites/favorites.gpx`, `favorites/favorites-<group>.gpx` | One layer per favorites group |
| Itinerary (map markers) | `itinerary.gpx` | Itinerary layers |
| Audio, video and photo notes | `avnotes/` | Audio, video and photo point layers |

See [Imported data](usage/data.md) for the details.

## Main features

- Direct connection to the phone (MTP) on Linux, Windows and macOS, or import from a local folder.
- Automatic search of the OsmAnd data folder on the phone, whatever the storage and the OsmAnd
  version (OsmAnd, OsmAnd+).
- Everything in one GeoPackage, layers sorted into groups, map zoomed on the imported data.
- Photo preview in map tips, "Open file" action for audio, video and photo notes.
- QGIS 3.22+ and QGIS 4, interface in English, Arabic, Chinese, French, Greek, Italian, Portuguese,
  Russian and Spanish.

!!! note "iPhone"
    Only OsmAnd on **Android** is supported. Feel free to lend the author an iPhone if you want
    iOS support :)

## Links

- Plugin page: [plugins.qgis.org](https://plugins.qgis.org/plugins/OsmAnd_bridge/)
- Source code: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge) (mirrored on
  [GitHub](https://github.com/sylsta/OsmAnd_bridge))
- Bug reports and feature requests: [issue tracker](https://github.com/sylsta/OsmAnd_bridge/issues)

## How to cite

If you use this plugin in scientific work, please cite:

> Sylvain Théry, « OsmAnd Bridge »: a QGIS 3/4 plugin that imports tracks, favorites, itinerary and
> AV notes from OsmAnd on Android devices. <https://doi.org/10.13140/RG.2.2.25138.16325>

## Credits

- Author: Sylvain Théry, CNRS, UMR 5281 ART-Dev. Licence: GNU GPL v3.
- The plugin icon comes from OsmAnd and is licensed under Creative Commons
  Attribution-NonCommercial-NoDerivatives.
- On Windows, MTP access uses the [comtypes](https://pypi.org/project/comtypes/) package, which the
  plugin can install for you with code taken from the [eqip](https://github.com/automaps/eqip) plugin.
- On macOS, phone access goes through [MacDroid](https://www.macdroid.app/).
- Location of the AV notes: OpenStreetMap short links, following the
  [OSM shortlink](https://wiki.openstreetmap.org/wiki/Shortlink) algorithm.
