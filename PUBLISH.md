git checkout main
git pull
git tag -a 2.5.0 -m "Version 2.5.0"
git push origin 2.5.0

Dans ton dépôt local, à jour :

git checkout main
git pull
git tag -a 2.5.0 -m "Version 2.5.0"
git push origin 2.5.0

Le tag doit s'appeler 2.5.0, sans v devant : la CI passe tel quel le nom du tag à qgis-plugin-ci package. Pousse-le vers GitLab Huma-Num (origin), pas vers GitHub.

Ce que fait la CI ensuite
Pipeline du tag : lint, puis tests, puis le job package, qui fabrique OsmAnd_bridge.2.5.0.zip avec qgis-plugin-ci, à partir de metadata.txt et du CHANGELOG. package ne démarre que si le lint et les tests unitaires passent.
Tester le zip : récupère-le dans les artefacts du job package (Build → Pipelines → pipeline du tag → package → Download). Installe-le dans QGIS avec Extensions → Installer depuis un ZIP.
Publier : dans ce même pipeline, clique sur ▶ du job release:plugins.qgis.org. Il est manuel exprès, pour te laisser tester le zip avant. Il envoie le zip sur plugins.qgis.org.
Sur plugins.qgis.org : selon ton statut sur le site, la nouvelle version est visible tout de suite, ou après validation par un modérateur.
