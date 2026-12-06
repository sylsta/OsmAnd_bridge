# Contributing

Bug reports, ideas and merge requests are welcome. Report bugs on the
[issue tracker](https://github.com/sylsta/OsmAnd_bridge/issues), with the content of the QGIS log
(**View → Panels → Log Messages**, tab *OsmAnd bridge*) when relevant.

## Repositories

The main repository is on [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge). Its CI
mirrors `main` to [GitHub](https://github.com/sylsta/OsmAnd_bridge): commit to GitLab, not to GitHub.

## Repository layout

The layout follows the [Oslandia QGIS plugin template](https://oslandia.gitlab.io/qgis/template-qgis-plugin/).

```text
OsmAnd_bridge/               the QGIS plugin itself (this folder is what ends up in the zip)
├── __init__.py              classFactory
├── __about__.py             metadata read from metadata.txt (title, version, URLs...)
├── metadata.txt
├── plugin_main.py           OsmAndBridge class: menus, toolbar, import workflow
├── core/                    pure Python logic (OsmAnd folder search, file names, tracks, favorites)
│                            and QGIS import functions
├── gui/                     import dialog, settings page in QGIS options
├── toolbelt/                logger, settings (QgsSettings), message boxes
├── extra_packages/          MTP access (KIO/gvfs on Linux, WPD on Windows); vendor/: comtypes,
│                            shipped as published upstream (see vendor/README.md)
└── resources/               icon, SVG markers, translations (i18n)
tests/
├── unit/                    tests that do not need QGIS
├── qgis/                    tests that need QGIS
└── fixtures/osmand_files/   sample OsmAnd data (tracks, favorites, itinerary, AV notes)
help/                        this documentation (MkDocs + Material, published on Read the Docs)
scripts/                     development scripts
requirements/                Python dependencies for development, tests, packaging, documentation
```

## Development environment

```bash
python3 -m venv .venv --system-site-packages   # system site packages give access to PyQGIS
source .venv/bin/activate
make install-dev                               # tools + git hooks (pre-commit)
```

To load the plugin in QGIS from your clone, link the package folder into the plugins folder of your
QGIS profile, e.g. on Linux:

```bash
ln -s "$PWD/OsmAnd_bridge" ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/OsmAnd_bridge
```

The *Plugin Reloader* plugin reloads it after a change. The debug mode (PyCharm remote debugger) is
turned on in the plugin settings page.

## Code style

Code is linted and formatted with [ruff](https://docs.astral.sh/ruff/) (configuration in `ruff.toml`),
run by [pre-commit](https://pre-commit.com/) on every commit:

```bash
make lint
```

- Keep Qt5 (QGIS 3) and Qt6 (QGIS 4) compatibility: try the Qt6 scoped enum first, then fall back to
  the Qt5 one.
- Keep the logic that does not need QGIS in pure Python modules of `core/`, so that it can be unit
  tested.

## Tests

```bash
make test        # unit tests, no QGIS needed
make test-qgis   # tests that need QGIS, from a QGIS Python environment
```

The GitLab CI runs the unit tests, and the QGIS tests in the `qgis/qgis` Docker image.

## Translations

### Plugin interface

The interface is translated with Qt Linguist files, in `OsmAnd_bridge/resources/i18n/`:

```bash
make i18n-update    # update the .ts files from the code (pylupdate5)
                    # translate the .ts files (Qt Linguist, Crowdin...)
make i18n-compile   # compile them into .qm files (lrelease)
```

- In a class, use `self.tr("...")`: the context is the class name.
- Outside of a class, use `QCoreApplication.translate("OsmAndBridge", "...")`: pylupdate5 puts a
  `self.tr()` call made outside of a class into an empty context, where Qt never looks it up.
- Never pass an f-string to `tr()`. Use placeholders and `format()`:
  `self.tr("Importing {file}").format(file=file)`, and keep the placeholders unchanged in the
  translations.
- Language codes are the two-letter ISO 639-1 codes used by QGIS (`el` for Greek).

### Documentation

Each page of `help/` exists in English (`page.en.md`) and in the other languages
(`page.fr.md`, `page.es.md`…). A page that is not translated is shown in English. Translations can
also be made on [Crowdin](https://crowdin.com/project/osmand-bridge).

## Documentation

The documentation is built with [MkDocs](https://www.mkdocs.org/), the
[Material](https://squidfunk.github.io/mkdocs-material/) theme and the
[static-i18n](https://ultrabug.github.io/mkdocs-static-i18n/) plugin, and published on
[Read the Docs](https://osmand-bridge.readthedocs.io/) at every push.

```bash
python3 -m pip install -r requirements/documentation.txt
make docs           # build the site in site/, stops on any warning
make docs-serve     # preview on http://127.0.0.1:8000 with live reload
```

MkDocs is pinned below version 2, which does not work with Material.

## Release

1. Add a `## X.Y.Z - YYYY-MM-DD` section to `CHANGELOG.md` and set `version=X.Y.Z` in `metadata.txt`.
   Inside the section, use `Added:`, `Changed:`, `Fixed:`… lines, not `###` headings. Then run
   `make changelog`: it writes the `changelog` of `metadata.txt` from `CHANGELOG.md`, with the
   release dates, and the version and its date into `CITATION.cff` (a unit test fails when they
   differ, or when the version of `metadata.txt` is not the last one of `CHANGELOG.md`).
2. Commit and push, wait for a green pipeline, then tag `X.Y.Z` and push the tag to GitLab Huma-Num.
3. The CI builds the zip with [qgis-plugin-ci](https://opengisch.github.io/qgis-plugin-ci/)
   (`package` job) and creates the GitLab release of the tag (`release:gitlab` job): release notes
   taken from `CHANGELOG.md`, and a direct link to the plugin zip (the "Download" button of a job
   zips its artifacts, hence a zip in a zip). Once lint, unit tests and package have passed, the
   `sync_tag_with_github` job copies the tag to the GitHub mirror, where the `Release on
   plugins.qgis.org` workflow creates the GitHub release and publishes the plugin (the runners of
   Huma-Num cannot reach plugins.qgis.org). Details in `PUBLISH.md`.

Locally: `make zip` builds a zip from the working tree, `make package` builds it with qgis-plugin-ci,
`make deploy` unzips it into a QGIS plugins folder.
