# Third-party packages shipped with the plugin

These packages are kept as published upstream, except the changes listed below: do not edit
them otherwise, update them.
`core/mtp_backend.py` appends this folder to `sys.path` only when the package is
not installed in the Python of QGIS, so that an installed version comes first.

## comtypes

- **Used for**: MTP access on Windows (`extra_packages/mtp_access_windows`), through the
  Windows Portable Devices COM API.
- **Version**: 1.5.0
- **Source**: <https://github.com/enthought/comtypes>, tag `1.5.0`
  (commit `7732dc3de25797e658d26f375e78310bd7febbda`)
- **Licence**: MIT, see `comtypes/LICENSE.txt`
- **Left out**: the `comtypes/test` folder (upstream tests)
- **Changed**:
  - line endings of `comtypes/gen/__init__.py` and `comtypes/messageloop.py` converted from CRLF
    to LF (as `git am` does);
  - `comtypes/client/_generate.py`, `_create_module()`: the "in memory system" branch, which ran
    the generated code with `exec()`, raises an error instead. plugins.qgis.org blocks a plugin
    containing `exec()` (Bandit B102), and the branch is never used: `_find_gen_dir()` always
    returns a folder. To re-apply after an update (`tests/unit/test_no_exec.py` fails until then).
- **Requires**: Python 3.9 or later (QGIS 3.22 ships Python 3.9 on Windows)

At first use, comtypes generates Python modules for the WPD interfaces into
`comtypes/gen/`. Generated files are not part of the repository (see `.gitignore`).

To update it:

```
git clone --depth 1 --branch <tag> https://github.com/enthought/comtypes /tmp/comtypes
rm -rf OsmAnd_bridge/extra_packages/vendor/comtypes
cp -r /tmp/comtypes/comtypes OsmAnd_bridge/extra_packages/vendor/
rm -rf OsmAnd_bridge/extra_packages/vendor/comtypes/test
find OsmAnd_bridge/extra_packages/vendor/comtypes -name '*.py' -exec sed -i 's/\r$//' {} +
cp /tmp/comtypes/LICENSE.txt OsmAnd_bridge/extra_packages/vendor/comtypes/
```

then re-apply the change of `comtypes/client/_generate.py` (no `exec()`, see above),
then update the version and commit above.
