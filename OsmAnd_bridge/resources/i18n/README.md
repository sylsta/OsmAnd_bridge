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

Translation files are named `OsmAnd_bridge_<language>.ts`. To add a language, add it to
`LANGUAGES` in `scripts/generate_translation_profile.py`.

cf. https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/plugins/plugins.html
