# Prise en main

Cet exemple importe toutes les données d'un téléphone branché en USB.

1. **Branchez le téléphone**, déverrouillez-le et choisissez **Transfert de fichiers** dans la
   notification USB.
2. Dans QGIS, cliquez sur l'icône **OsmAnd** de la barre d'outils, ou sur **Extensions → OsmAnd
   bridge → Import de traces, favoris, marques et notes audios, vidéos et photos**.
3. Choisissez **un appareil Android**. Lisez l'avertissement sur l'accès MTP, puis choisissez votre téléphone dans
   la liste (le bouton **↻** *Rafraîchir la liste des appareils* actualise la liste).
4. Cliquez sur le bouton *Recherche des fichiers OsmAnd* à côté de la liste. L'extension cherche le dossier OsmAnd sur
   le téléphone et copie les données. Si elle trouve plusieurs dossiers OsmAnd, choisissez-en un dans
   la liste : le plus récemment utilisé est présélectionné.
5. Dans la fenêtre, les traces enregistrées sont sélectionnées (les autres traces de `tracks/` sont aussi
   listées : sélectionnez celles que vous voulez) et les cases **Favoris**, **Itinéraire** et **Notes
   audiovisuelles** sont cochées quand ces données existent. Décochez ce que vous ne voulez pas.
6. **Choisissez le dossier de destination** sur votre ordinateur, puis cliquez sur **OK**.

À la fin, les couches sont rangées par groupes dans le panneau **Couches**, la carte est zoomée sur les
données importées et un message annonce la fin de l'import.

!!! tip "Sans brancher le téléphone"
    Copiez le dossier de données d'OsmAnd sur votre ordinateur (celui qui contient `itinerary.gpx`,
    `tracks/`, `favorites/` et `avnotes/`), choisissez **un répertoire local** à l'étape 3 et sélectionnez ce
    dossier.

Ensuite : [comment se passe l'import](usage/import.md) et [ce que vous obtenez dans QGIS](usage/result.md).
