# Contributing to OsmAnd bridge

Bug reports and pull requests are welcome on the [issue tracker](https://github.com/sylsta/OsmAnd_bridge/issues).

## Repository layout

The layout follows the [Oslandia QGIS plugin template](https://oslandia.gitlab.io/qgis/template-qgis-plugin/).

```text
OsmAnd_bridge/               the QGIS plugin itself (this folder is what ends up in the zip)
├── __init__.py              classFactory
├── __about__.py             metadata read from metadata.txt (title, version, URLs...)
├── metadata.txt
├── plugin_main.py           OsmAndBridge class: menus, toolbar, import workflow
├── requirements.txt         runtime dependencies installed by the plugin (comtypes, Windows)
├── core/                    import of GPX files and AV notes, GeoPackage helpers
├── gui/                     import dialog, settings page in QGIS options
├── toolbelt/                logger, settings (QgsSettings), message boxes
├── extra_packages/          MTP access (KIO/gvfs on Linux, WPD on Windows)
└── resources/               icon, SVG markers, translations (i18n)
tests/
├── unit/                    tests that do not need QGIS
├── qgis/                    tests that need QGIS
└── fixtures/osmand_files/   sample OsmAnd data (tracks, favorites, itinerary, AV notes)
help/                        user documentation (MkDocs, published on Read the Docs)
scripts/                     development scripts
requirements/                Python dependencies for development, tests, packaging, docs
```

## Development environment

```bash
python3 -m venv .venv --system-site-packages   # system site packages give access to PyQGIS
source .venv/bin/activate
make install-dev                               # tools + git hooks (pre-commit)
```

To load the plugin in QGIS from your clone, link the package folder into your QGIS profile plugins folder, e.g. on Linux:

```bash
ln -s "$PWD/OsmAnd_bridge" ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/OsmAnd_bridge
```

The *Plugin Reloader* plugin is handy to reload it after a change. Debug mode (PyCharm remote debugger) is enabled in the plugin settings page.

## Code style

Code is linted and formatted with [ruff](https://docs.astral.sh/ruff/) (configuration in `ruff.toml`), run by [pre-commit](https://pre-commit.com/) on every commit:

```bash
make lint
```

Keep Qt5 (QGIS 3) and Qt6 (QGIS 4) compatibility: try the Qt6 scoped enum first, then fall back to the Qt5 one.

## Tests

```bash
make test        # unit tests, no QGIS needed
make test-qgis   # tests that need QGIS, from a QGIS Python environment
```

## Translations

See [OsmAnd_bridge/resources/i18n/README.md](OsmAnd_bridge/resources/i18n/README.md).

## Release

1. Add a `## X.Y.Z - YYYY-MM-DD` section to `CHANGELOG.md` and set `version=X.Y.Z` in `metadata.txt`.
2. Commit, then tag `X.Y.Z` and push the tag to GitLab (Huma-Num).
3. The CI builds the zip with [qgis-plugin-ci](https://opengisch.github.io/qgis-plugin-ci/) (`package` job).
   The `release:plugins.qgis.org` job, started by hand, publishes it on plugins.qgis.org
   (CI/CD variables `OSGEO_USER_NAME` and `OSGEO_USER_PASSWORD` needed).

Locally: `make zip` builds a zip from the working tree, `make package` builds it with qgis-plugin-ci.

## Git repositories

The main repository is on [Huma-Num GitLab](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge).
Its CI mirrors `main` to [GitHub](https://github.com/sylsta/OsmAnd_bridge): commit to GitLab, not to GitHub.
