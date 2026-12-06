# Publier une version d'OsmAnd bridge

Procédure pour publier la version `X.Y.Z` (exemple : `2.5.0`). Toutes les commandes se lancent à la
racine du dépôt local, dans l'environnement de développement (`make install-dev` la première fois).

Le dépôt de référence est **GitLab Huma-Num** (`origin`). GitHub n'est qu'un miroir mis à jour par la
CI : on ne pousse jamais dessus.

## 0. Une seule fois : préparer GitLab

Dans le projet GitLab Huma-Num :

1. *Settings → CI/CD → Variables* : créer `OSGEO_USER_NAME` et `OSGEO_USER_PASSWORD` (identifiants
   OSGeo, ceux de plugins.qgis.org), cochées **Masked** et **Protected**.
2. *Settings → Repository → Protected tags* : protéger le motif `[0-9]*`. Une variable *Protected*
   n'est transmise qu'aux tags protégés : sans cela, la publication part sans identifiants et échoue.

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

Dans le pipeline du tag, cliquer sur ▶ du job `release:plugins.qgis.org` (manuel exprès, pour avoir
testé le zip avant). Il envoie sur plugins.qgis.org le zip du job `package`, celui qu'on a testé,
avec `scripts/upload_plugins_qgis.py`.

Le journal du job affiche d'abord les variables de proxy présentes et les adresses de
plugins.qgis.org, puis `Uploaded: plugin …, version …`. En cas d'échec :

- `OSGEO_USER_NAME and OSGEO_USER_PASSWORD are empty` : le tag n'est pas protégé (étape 0) ;
- `HTTP error 401` ou `403` : identifiants OSGeo faux ;
- `Refused by the server: …` : le message de plugins.qgis.org (version déjà publiée,
  `metadata.txt` refusé…) ;
- `Connection failed: …` : le runner n'atteint pas plugins.qgis.org ; si le journal dit
  `Proxy variables set: none`, il n'a pas d'accès Internet : voir avec Huma-Num.

Relancer le job (bouton *Retry*) ne refait pas le zip : on peut le relancer sans risque.

Selon le statut du compte sur plugins.qgis.org, la version est visible tout de suite ou après
validation par un modérateur.

Le tag arrive sur GitHub au prochain push sur `main` (le miroir recopie aussi les tags).

## Revenir en arrière

### Avant la publication sur plugins.qgis.org : refaire le tag

Le tag est faux, ou la version doit être corrigée :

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

Si le tag était déjà arrivé sur GitHub, le prochain push sur `main` y recopie le nouveau.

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
