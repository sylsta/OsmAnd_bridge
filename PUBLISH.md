# Publier une version d'OsmAnd bridge

Procédure pour publier la version `X.Y.Z` (exemple : `2.5.0`). Toutes les commandes se lancent à la
racine du dépôt local, dans l'environnement de développement (`make install-dev` la première fois).

Le dépôt de référence est **GitLab Huma-Num** (`origin`). GitHub n'est qu'un miroir mis à jour par la
CI : on ne pousse jamais dessus.

Qui fait quoi :

- **GitLab** teste, fabrique le zip et crée la release GitLab ;
- **GitHub** publie sur plugins.qgis.org, car les runners de Huma-Num n'ont pas d'accès Internet
  (`Network is unreachable`). Le job `sync_with_github` du pipeline du tag recopie le tag sur
  GitHub, ce qui lance le workflow `.github/workflows/release.yml` ; sa publication attend ton
  approbation.

## 0. Une seule fois : préparer GitLab et GitHub

Dans le projet GitLab Huma-Num :

1. *Settings → Repository → Protected tags* : protéger le motif `[0-9]*`. La variable
   `GITHUB_SSH_KEY` (miroir) est *Protected* : elle n'est transmise qu'aux branches et tags protégés.
2. Les variables `OSGEO_USER_NAME` et `OSGEO_USER_PASSWORD` de *Settings → CI/CD → Variables* ne
   servent plus : les supprimer.

Sur GitHub, dans `sylsta/OsmAnd_bridge` :

1. *Settings → Actions → General* : Actions autorisées.
2. *Settings → Environments → New environment* : nom `plugins.qgis.org` (exactement), puis :
   - *Required reviewers* : soi-même ;
   - *Deployment branches and tags* : *Selected branches and tags*, règle de **tag** `[0-9]*` ;
   - *Environment secrets* : `OSGEO_USER_NAME` et `OSGEO_USER_PASSWORD` (identifiants OSGeo, ceux
     de plugins.qgis.org).

## 1. Préparer la version

1. Se mettre à jour :

   ```
   git checkout main
   git pull
   ```

2. Dans `CHANGELOG.md`, juste après la ligne `<!-- --8<-- [start:changelog] -->`, ajouter la section
   de la version :

   ```
   ## X.Y.Z - AAAA-MM-JJ

   Added:

   - ...

   Fixed:

   - ...
   ```

   Des lignes `Added:`, `Changed:`, `Fixed:`, jamais de titres `###`. Ne pas toucher aux deux balises
   `<!-- --8<-- ... -->` : la documentation en a besoin.

3. Dans `OsmAnd_bridge/metadata.txt`, mettre `version=X.Y.Z`.

4. Recopier le CHANGELOG dans `metadata.txt` (avec les dates) :

   ```
   make changelog
   ```

5. Si des textes de l'interface ont changé, mettre à jour et compiler les traductions :

   ```
   make i18n-update      # si du code ou un .ui a changé
   make i18n-compile     # toujours avant une version : les .qm livrés
   ```

## 2. Vérifier en local

```
make lint             # pre-commit : ruff, fins de fichier, espaces...
make test             # tests unitaires, dont la cohérence CHANGELOG.md / metadata.txt
make docs             # la documentation se construit sans avertissement
make deploy           # installe le zip dans DEPLOY_DIR pour un essai dans QGIS
```

Pour `make deploy`, régler le dossier des extensions de QGIS, par exemple
`make deploy DEPLOY_DIR=~/.local/share/QGIS/QGIS3/profiles/default/python/plugins`, puis relancer
QGIS et faire un import réel (téléphone ou dossier).

## 3. Pousser et attendre la CI

```
git add -A
git commit -m "Version X.Y.Z"
git push origin main
```

Attendre que le pipeline de `main` soit **vert** : `lint`, `test:unit`, et vérifier aussi `test:qgis`
et `docs` (ils ne bloquent pas le pipeline, mais doivent passer).

## 4. Poser le tag

```
git tag -a X.Y.Z -m "Version X.Y.Z"
git push origin X.Y.Z
```

Le tag s'appelle `X.Y.Z`, **sans `v`** : la CI passe son nom tel quel à qgis-plugin-ci.

## 5. Vérifier ce que produit la CI

Dans *Build → Pipelines*, le pipeline du tag lance `lint`, les tests, puis :

- `package` : fabrique `OsmAnd_bridge.X.Y.Z.zip` ;
- `release:gitlab` : crée la release GitLab, avec les notes de la version et un lien direct vers le
  zip.

Récupérer le zip **seul** (le bouton « Télécharger » d'un job donne un zip contenant le zip) :

- *Deploy → Releases → X.Y.Z*, lien `OsmAnd_bridge.X.Y.Z.zip` (pas les « Source code », qui sont des
  archives du dépôt) ;
- ou l'URL directe
  `https://gitlab.huma-num.fr/sthery/OsmAnd_bridge/-/jobs/artifacts/X.Y.Z/raw/OsmAnd_bridge.X.Y.Z.zip?job=package`.

Puis vérifier :

1. dans le zip, `OsmAnd_bridge/metadata.txt` : `version=X.Y.Z` et le `changelog` avec les dates ;
2. dans QGIS : *Extensions → Installer/Gérer les extensions → Installer depuis un ZIP*, puis un
   import réel.

## 6. Publier sur plugins.qgis.org

Sur GitHub, *Actions → Release on plugins.qgis.org*, ouvrir l'exécution du tag `X.Y.Z` (elle part
dès que le job `sync_with_github` du pipeline du tag est passé) :

1. le job `package` refait le zip à partir du même tag, avec le même outil : contenu identique à
   celui de GitLab ;
2. le job `publish` attend : *Review deployments → plugins.qgis.org → Approve and deploy*, une fois
   le zip de GitLab testé (étape 5). *Reject* l'annule.

Pas d'exécution pour le tag ? GitHub n'en lance pas quand plus de trois tags arrivent d'un coup
(premier passage du miroir, par exemple). La lancer à la main : *Run workflow*, champ *Tag* =
`X.Y.Z`.

Le journal du job `publish` affiche les variables de proxy présentes et les adresses de
plugins.qgis.org, puis `Uploaded: plugin …, version …`. En cas d'échec :

- `OSGEO_USER_NAME and OSGEO_USER_PASSWORD are empty` : secrets absents de l'environnement
  `plugins.qgis.org` (étape 0) ;
- `HTTP error 401` ou `403` : identifiants OSGeo faux ;
- `Refused by the server: …` : le message de plugins.qgis.org (version déjà publiée,
  `metadata.txt` refusé…) ;
- `Connection failed: …` : plugins.qgis.org injoignable ; réessayer plus tard
  (*Re-run failed jobs*).

Selon le statut du compte sur plugins.qgis.org, la version est visible tout de suite ou après
validation par un modérateur.

## Revenir en arrière

### Avant la publication sur plugins.qgis.org : refaire le tag

Le tag est faux, ou la version doit être corrigée :

0. Sur GitHub, si l'exécution du tag attend l'approbation : *Review deployments → Reject*.
1. Supprimer la release GitLab, si elle a été créée : *Deploy → Releases → X.Y.Z → Edit → Delete*
   (sinon GitLab refuse de recréer une release du même nom).
2. Supprimer le tag, en local et sur GitLab :

   ```
   git tag -d X.Y.Z
   git push origin :refs/tags/X.Y.Z
   ```

   Un tag protégé peut être refusé par `git push` : le supprimer alors dans *Code → Tags → X.Y.Z →
   Delete tag*.
3. Corriger, commiter, pousser, attendre un pipeline vert (étapes 1 à 3).
4. Reposer le tag sur le nouveau commit (étape 4) :

   ```
   git pull
   git tag -a X.Y.Z -m "Version X.Y.Z"
   git push origin X.Y.Z
   ```

Le pipeline du nouveau tag le recopie sur GitHub (à la place de l'ancien) et relance la publication,
qui attend de nouveau l'approbation.

### Après la publication sur plugins.qgis.org : nouvelle version

plugins.qgis.org refuse de republier un numéro de version : ne pas déplacer le tag. Publier une
version corrective `X.Y.(Z+1)` en reprenant la procédure depuis l'étape 1.

Pour retirer une version publiée défectueuse : sur plugins.qgis.org, page de l'extension, onglet des
versions, la supprimer (ou la marquer comme non approuvée) ; les utilisateurs se voient alors
proposer la version précédente.

### Annuler la version avant le tag

Rien n'est publié tant que le tag n'est pas poussé : annuler le commit de version avec

```
git revert <commit>
git push origin main
```

(`git revert` plutôt que `git reset` : `main` est déjà poussée et recopiée sur GitHub.)
