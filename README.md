[![OSmAnd](https://img.shields.io/badge/OsmAnd-compatible-orange)](https://osmand.net/)
[![QGIS Version](https://img.shields.io/badge/QGIS-3.22%2B%20%7C%204-green)](https://qgis.org)
[![Documentation](https://img.shields.io/badge/docs-readthedocs-blue)](https://osmand-bridge.readthedocs.io/)
[![QGIS.org](https://img.shields.io/badge/QGIS.org-published-yellow)](https://plugins.qgis.org/plugins/OsmAnd_bridge/#plugin-versions)
![license](https://img.shields.io/badge/License-GPL_v3.0-blue)
![release](https://img.shields.io/badge/release-v2.4.0-purple.svg)

# OsmAnd bridge

**Documentation:** <https://osmand-bridge.readthedocs.io/> (English, العربية, Ελληνικά, Español, Français, Italiano, Português, Русский, 中文)

| ![OsmAnd_logo.png](OsmAnd_bridge/resources/images/OsmAnd_logo.png) | Import tracks, favorites, itinerary and AV notes from [OsmAnd ](https://osmand.net/)on an **Android device*** to QGIS 3.x. Data are organized by type (point/lines) and audiovisual notes (sounds, pictures and movies) are downloaded and spatialised. Geographical data are stored in a gpkg file while AV notes are stored in their original file format.<br/><br>A direct connexion can be establish with the device, or data can be taken from a copy of OsmAnd directory on an hard drive. Supposed to work natively on Linux and Windows. MacOS users needs to use macDroid (even its free version) or similar. Feel free to fork the code and/or to send feedback, especially if something goes wrong with this plugin. |
|:------------------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

*Feel free to buy me an Iphone, if you want this plugin to support this device :)

### Credits and acknowledgment

  * Plugin's icon is taken from OsmAnd and licensed under Creative Commons Non-commercial No Derivative Works.  

  * Under windows this plugin depends on the [COMTYPES](https://pypi.org/project/comtypes/) python package.
Since it's not in the python standard library, it has to be installed. This may be done automatically with this plugin using piece of code taken from the [eqip ](https://plugins.qgis.org/plugins/eqip/#plugin-details) plugin for QGIS.
https://github.com/automaps/eqip

  * Device connection under macOS needs macDroid to be be installed (even its free version).  
https://www.macdroid.app/

This plugin has been tested with QGIS 3.44, and QGIS 4.0 under:  
- GNU/Linux Debian 12 & 13 with KDE, Gnome and XFCE;  
- Windows 11 in a VM;  
- macOS Catalina in a VM.

Plesae report any bug or functionality you would like to be implemented.

### Development

The project follows the [Oslandia QGIS plugin template](https://oslandia.gitlab.io/qgis/template-qgis-plugin/): the plugin code lives in the [`OsmAnd_bridge/`](OsmAnd_bridge) folder. See [CONTRIBUTING.md](CONTRIBUTING.md) to set up a development environment, run the tests and publish a release.
