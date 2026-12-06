# Contribuer

Les signalements de bugs, les idées et les demandes de fusion sont les bienvenus. Signalez les bugs sur
le [suivi des tickets](https://github.com/sylsta/OsmAnd_bridge/issues), avec le contenu du journal de
QGIS (**Vue → Panneaux → Journal des messages**, onglet *OsmAnd bridge*) quand c'est utile.

## Dépôts

Le dépôt principal est sur [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge). Sa CI
copie `main` sur [GitHub](https://github.com/sylsta/OsmAnd_bridge) : commitez sur GitLab, pas sur
GitHub.

## Organisation du dépôt

L'organisation suit le [modèle d'extension QGIS d'Oslandia](https://oslandia.gitlab.io/qgis/template-qgis-plugin/).

```text
OsmAnd_bridge/               l'extension QGIS elle-même (ce dossier forme le zip)
├── __init__.py              classFactory
├── __about__.py             métadonnées lues dans metadata.txt (titre, version, URL…)
├── metadata.txt
├── plugin_main.py           classe OsmAndBridge : menus, barre d'outils, déroulement de l'import
├── core/                    logique en Python pur (recherche du dossier OsmAnd, noms de fichiers,
│                            traces, favoris) et fonctions d'import QGIS
├── gui/                     fenêtre d'import, page de réglages dans les options de QGIS
├── toolbelt/                journal, réglages (QgsSettings), boîtes de message
├── extra_packages/          accès MTP (KIO/gvfs sous Linux, WPD sous Windows) ; vendor/ : comtypes,
│                            livré tel que publié (voir vendor/README.md)
└── resources/               icône, symboles SVG, traductions (i18n)
tests/
├── unit/                    tests sans QGIS
├── qgis/                    tests qui demandent QGIS
└── fixtures/osmand_files/   données OsmAnd d'exemple (traces, favoris, itinéraire, notes AV)
help/                        cette documentation (MkDocs + Material, publiée sur Read the Docs)
scripts/                     scripts de développement
requirements/                dépendances Python pour le développement, les tests, le paquet, la doc
```

## Environnement de développement

```bash
python3 -m venv .venv --system-site-packages   # les paquets système donnent accès à PyQGIS
source .venv/bin/activate
make install-dev                               # outils + hooks git (pre-commit)
```

Pour charger l'extension dans QGIS depuis votre clone, faites un lien du dossier du paquet dans le
dossier des extensions de votre profil QGIS, par exemple sous Linux :

```bash
ln -s "$PWD/OsmAnd_bridge" ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/OsmAnd_bridge
```

L'extension *Plugin Reloader* la recharge après une modification. Le mode débogage (débogueur distant
PyCharm) s'active dans la page de réglages de l'extension.

## Style de code

Le code est vérifié et formaté avec [ruff](https://docs.astral.sh/ruff/) (configuration dans
`ruff.toml`), lancé par [pre-commit](https://pre-commit.com/) à chaque commit :

```bash
make lint
```

- Gardez la compatibilité Qt5 (QGIS 3) et Qt6 (QGIS 4) : essayez d'abord l'énumération Qt6, puis
  repliez-vous sur celle de Qt5.
- Gardez la logique qui n'a pas besoin de QGIS dans des modules en Python pur de `core/`, pour pouvoir
  la tester.

## Tests

```bash
make test        # tests unitaires, sans QGIS
make test-qgis   # tests qui demandent QGIS, depuis un environnement Python de QGIS
```

La CI GitLab lance les tests unitaires, et les tests QGIS dans l'image Docker `qgis/qgis`.

## Traductions

### Interface de l'extension

L'interface est traduite avec des fichiers Qt Linguist, dans `OsmAnd_bridge/resources/i18n/` :

```bash
make i18n-update    # met à jour les fichiers .ts depuis le code (pylupdate5)
                    # traduisez les fichiers .ts (Qt Linguist, Crowdin…)
make i18n-compile   # les compile en fichiers .qm (lrelease)
```

- Dans une classe, utilisez `self.tr("...")` : le contexte est le nom de la classe.
- Hors d'une classe, utilisez `QCoreApplication.translate("OsmAndBridge", "...")` : pylupdate5 range
  un appel à `self.tr()` fait hors d'une classe dans un contexte vide, où Qt ne le cherche jamais.
- Ne passez jamais de f-string à `tr()`. Utilisez des variables et `format()` :
  `self.tr("Importing {file}").format(file=file)`, et gardez les variables telles quelles dans les
  traductions.
- Les codes de langue sont les codes ISO 639-1 à deux lettres utilisés par QGIS (`el` pour le grec).

### Documentation

Chaque page de `help/` existe en anglais (`page.en.md`) et dans les autres langues (`page.fr.md`,
`page.es.md`…). Une page non traduite s'affiche en anglais. Les traductions peuvent aussi se faire sur
[Crowdin](https://crowdin.com/project/osmand-bridge).

## Documentation

La documentation est construite avec [MkDocs](https://www.mkdocs.org/), le thème
[Material](https://squidfunk.github.io/mkdocs-material/) et l'extension
[static-i18n](https://ultrabug.github.io/mkdocs-static-i18n/), et publiée sur
[Read the Docs](https://osmand-bridge.readthedocs.io/) à chaque push.

```bash
python3 -m pip install -r requirements/documentation.txt
make docs           # construit le site dans site/, s'arrête au moindre avertissement
make docs-serve     # aperçu sur http://127.0.0.1:8000, rechargé à chaque modification
```

MkDocs est limité aux versions 1.x : MkDocs 2 ne fonctionne pas avec Material.

## Publier une version

1. Ajoutez une section `## X.Y.Z - AAAA-MM-JJ` à `CHANGELOG.md` et mettez `version=X.Y.Z` dans
   `metadata.txt`. Dans la section, utilisez des lignes `Added:`, `Changed:`, `Fixed:`…, pas des
   titres `###`. Lancez ensuite `make changelog` : il écrit le `changelog` de `metadata.txt` à partir
   de `CHANGELOG.md`, avec les dates de version, et la version et sa date dans `CITATION.cff` (un
   test unitaire échoue s'ils diffèrent, ou si la version de `metadata.txt` n'est pas la dernière
   du `CHANGELOG.md`).
2. Commitez et poussez, attendez un pipeline vert, puis posez le tag `X.Y.Z` et poussez-le sur GitLab
   Huma-Num.
3. La CI construit le zip avec [qgis-plugin-ci](https://opengisch.github.io/qgis-plugin-ci/) (job
   `package`) et crée la release GitLab du tag (job `release:gitlab`) : notes de version tirées de
   `CHANGELOG.md`, et lien direct vers le zip de l'extension (le bouton « Télécharger » d'un job
   zippe ses artefacts, d'où un zip dans un zip). Une fois le lint, les tests unitaires et le
   paquet passés, le job `sync_tag_with_github` recopie le tag sur le miroir GitHub, où le workflow
   `Release on plugins.qgis.org` crée la release GitHub et publie l'extension (les runners de
   Huma-Num n'atteignent pas plugins.qgis.org). Détails dans `PUBLISH.md`.

En local : `make zip` construit un zip depuis le dossier de travail, `make package` le construit avec
qgis-plugin-ci, `make deploy` le décompresse dans un dossier d'extensions de QGIS.
