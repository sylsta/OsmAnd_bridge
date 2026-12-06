<p align="center">
  <img src="OsmAnd_bridge/resources/images/OsmAnd_logo.png" alt="OsmAnd bridge" width="96">
</p>

<h1 align="center">OsmAnd bridge</h1>

<p align="center">
  <strong>Import tracks, favorites, itinerary and AV notes from OsmAnd into QGIS 3 and 4</strong>
</p>

<p align="center">
  <a href="https://plugins.qgis.org/plugins/OsmAnd_bridge/"><img alt="QGIS.org" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fplugins.qgis.org%2Fplugins%2FOsmAnd_bridge%2Fjson&query=%24.latest_version&label=QGIS.org&color=4c1&logo=qgis&logoColor=white"></a>
  <a href="https://plugins.qgis.org/plugins/OsmAnd_bridge/#plugin-versions"><img alt="Downloads" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fplugins.qgis.org%2Fplugins%2FOsmAnd_bridge%2Fjson&query=%24.downloads&label=Downloads&color=4c1"></a>
  <a href="https://plugins.qgis.org/plugins/OsmAnd_bridge/#plugin-versions"><img alt="QGIS minimum version" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fplugins.qgis.org%2Fplugins%2FOsmAnd_bridge%2Fjson&query=%24.versions%5B0%5D.qgis_min&label=QGIS&prefix=%E2%89%A5%20&color=589632"></a>
  <img alt="Platforms" src="https://img.shields.io/badge/platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey">
  <a href="LICENSE"><img alt="Licence" src="https://img.shields.io/badge/license-GPL--3.0--or--later-blue"></a>
  <a href="https://doi.org/10.13140/RG.2.2.25138.16325"><img alt="DOI" src="https://img.shields.io/badge/DOI-10.13140%2FRG.2.2.25138.16325-blue"></a>
  <br>
  <a href="https://gitlab.huma-num.fr/sthery/OsmAnd_bridge/-/pipelines?ref=main"><img alt="CI" src="https://img.shields.io/gitlab/pipeline-status/sthery%2FOsmAnd_bridge?gitlab_url=https%3A%2F%2Fgitlab.huma-num.fr&branch=main&logo=gitlab&label=CI"></a>
  <a href="https://gitlab.huma-num.fr/sthery/OsmAnd_bridge/-/pipelines?ref=main"><img alt="Coverage" src="https://img.shields.io/gitlab/pipeline-coverage/sthery%2FOsmAnd_bridge?gitlab_url=https%3A%2F%2Fgitlab.huma-num.fr&branch=main&job_name=test%3Aunit&label=coverage"></a>
  <a href="https://osmand-bridge.readthedocs.io/"><img alt="Documentation" src="https://img.shields.io/readthedocs/osmand-bridge?label=docs&logo=readthedocs&logoColor=white"></a>
  <a href="https://github.com/sylsta/OsmAnd_bridge/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/sylsta/OsmAnd_bridge/main"></a>
</p>

<p align="center">
  <a href="https://osmand-bridge.readthedocs.io/">Documentation</a> ·
  <a href="https://osmand-bridge.readthedocs.io/en/latest/install/">Installation</a> ·
  <a href="https://github.com/sylsta/OsmAnd_bridge/issues">Report a bug</a> ·
  <a href="#how-to-cite">How to cite</a>
</p>

Import tracks, favorites, itinerary and AV notes from [OsmAnd](https://osmand.net/) on an **Android device**\* to QGIS 3 and 4. Data are organized by type (points/lines) and audiovisual notes (sounds, pictures and movies) are downloaded and spatialised. Geographical data are stored in a GeoPackage file while AV notes are stored in their original file format.

A direct connection can be established with the device, or data can be taken from a copy of the OsmAnd folder on a hard drive. Works natively on Linux and Windows; macOS users need macDroid (even its free version) or similar. Feel free to fork the code and/or to send feedback, especially if something goes wrong with this plugin.

The documentation is available in English, العربية, Ελληνικά, Español, Français, Italiano, Português, Русский and 中文.

\*Feel free to buy me an iPhone, if you want this plugin to support this device :)

### Credits and acknowledgment

  * Plugin's icon is taken from OsmAnd and licensed under Creative Commons Non-commercial No Derivative Works.  

  * Under Windows, MTP access uses the [comtypes](https://pypi.org/project/comtypes/) Python package (MIT licence), shipped with the plugin in `OsmAnd_bridge/extra_packages/vendor/`: nothing to install.

  * Device connection under macOS needs macDroid to be be installed (even its free version).  
https://www.macdroid.app/

This plugin has been tested with QGIS 3.44, and QGIS 4.0 under:  
- GNU/Linux Debian 12 & 13 with KDE, Gnome and XFCE;  
- Windows 11 in a VM;  
- macOS Catalina in a VM.

Plesae report any bug or functionality you would like to be implemented.

### How to cite

If you use this plugin in scientific work, please cite:

> Sylvain Théry, « OsmAnd Bridge »: a QGIS 3/4 plugin that imports tracks, favorites, itinerary and
> AV notes from OsmAnd on Android devices. <https://doi.org/10.13140/RG.2.2.25138.16325>

[CITATION.cff](CITATION.cff) holds the full metadata (version, ORCID…); on GitHub, the "Cite this repository" button gives it in APA and BibTeX.

### Development

[![Interface languages](https://img.shields.io/badge/interface-9%20languages-informational)](OsmAnd_bridge/resources/i18n)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://pre-commit.com/)

The project follows the [Oslandia QGIS plugin template](https://oslandia.gitlab.io/qgis/template-qgis-plugin/): the plugin code lives in the [`OsmAnd_bridge/`](OsmAnd_bridge) folder. See [CONTRIBUTING.md](CONTRIBUTING.md) to set up a development environment, run the tests and publish a release.
