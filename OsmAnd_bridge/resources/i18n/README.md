## To generate the plugin's i18n files

From the repository root folder:

1. Update the translation files (`*.ts`) from the Python sources and `.ui` forms
   (generates `plugin_translation.pro`, then runs `pylupdate5`):

   ```bash
   make i18n-update
   ```

2. Translate the `*.ts` files (Qt Linguist, Crowdin...).

3. Compile them into `*.qm` files (`lrelease`):

   ```bash
   make i18n-compile
   ```

Translation files are named `OsmAnd_bridge_<language>.ts`, with the two-letter ISO 639-1
language code QGIS uses (`el` for Greek, not `gr`). To add a language, add it to
`LANGUAGES` in `scripts/generate_translation_profile.py`.

cf. https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/plugins/plugins.html

### Rules for translatable strings

- In a class, use `self.tr("...")`: the context is the class name.
- Outside of a class (module functions, e.g. `core/import_process.py`), use
  `QCoreApplication.translate("OsmAndBridge", "...")`: pylupdate5 would put a `self.tr()`
  call made there into an empty context, where Qt never looks it up.
- Never pass an f-string to `tr()`: the string must be found in the `.ts` file as is.
  Use placeholders and `format()` instead: `self.tr("Importing {file}").format(file=file)`,
  and keep the placeholders unchanged in the translations.
