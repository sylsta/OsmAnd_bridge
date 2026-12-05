# Données importées

## Traces enregistrées

Le tableau liste les fichiers GPX enregistrés par OsmAnd dans `tracks/rec/`, y compris dans ses
sous-dossiers mensuels (`tracks/rec/2026-12/…`) créés quand OsmAnd est réglé pour ranger les traces par
mois. Pour chaque trace, il affiche le nom du fichier (précédé de son sous-dossier), sa taille et sa
date de dernière modification. Toutes les traces sont sélectionnées par défaut.

Chaque fichier GPX peut contenir plusieurs sortes d'objets. Une couche est créée pour chaque sorte non
vide :

| Contenu GPX | Nom de la couche | Groupe |
|---|---|---|
| Waypoints | `<fichier>_waypoints` | Waypoints |
| Routes | `<fichier>_routes` | Routes |
| Traces | `<fichier>_tracks` | Traces |
| Points de route | `<fichier>_route_points` | Points de route |
| Points de trace | `<fichier>_track_points` | Points de trace |

## Favoris

La case **Favoris** est disponible quand le dossier `favorites/` contient des fichiers de favoris. Les
versions récentes d'OsmAnd enregistrent un fichier par groupe de favoris :

- `favorites.gpx` : les favoris sans groupe ;
- `favorites-<groupe>.gpx` : un fichier par groupe, par exemple `favorites-Restaurants.gpx` ;
- `favourites.gpx` : ancien nom, toujours lu.

Chaque fichier est importé dans ses propres couches (par exemple `favorites-Restaurants_waypoints`),
toutes dans le groupe **Favoris**.

## Itinéraire

`itinerary.gpx` contient les **marqueurs de carte** d'OsmAnd. Ses couches vont dans le groupe
**Itinéraire**. OsmAnd réécrit ce fichier à chaque démarrage, il est donc souvent vide : rien n'est
créé dans ce cas.

## Notes audio, vidéo et photo

La case **Notes audiovisuelles** est disponible quand `avnotes/` contient des fichiers multimédias. Les
types de fichiers reconnus par OsmAnd sont importés :

| Type | Extensions | Couche |
|---|---|---|
| Audio | `3gp`, `3gpp`, `3ga`, `mp3`, `m4a`, `aac`, `wav`, `ogg`, `oga`, `opus`, `amr` | Notes audio |
| Vidéo | `mp4`, `m4v`, `mov`, `avi`, `mkv`, `webm` | Notes vidéo |
| Photo | `jpg`, `jpeg`, `png`, `gif`, `webp`, `bmp`, `heic`, `heif`, `svg`, `tif`, `tiff` | Notes photo |

### Position d'une note

OsmAnd n'enregistre pas la position dans le fichier multimédia : il l'encode dans le **nom du
fichier**, sous la forme d'un lien court OpenStreetMap (8 caractères suivis de `--`, précision d'environ
1 à 2 m). Les deux formats de nom utilisés par OsmAnd sont lus :

| Format | Exemple |
|---|---|
| Actuel : `<Type>_<date>_<lien court>[_<n>].<ext>` | `Photo_2026-12-05_16-55-00_xVygQgkE--.jpg` |
| Ancien : `<lien court>.<n>.<ext>` | `xVygQgkE--.1.jpg` |

Une description ajoutée dans OsmAnd devant le nom est aussi reconnue, par exemple
`Mon rond-point xVygQgkE--.1.jpg`. Elle est enregistrée dans le champ `description` ; la date de la
note (format actuel seulement) dans le champ `date`.

!!! note "Notes sans position"
    Une note prise sans position GPS n'a pas de lien court dans son nom (par exemple
    `Audio_2026-12-05_16-55-00.3gp`). Elle ne peut pas être placée sur la carte : elle n'est pas
    importée, et un avertissement liste ces fichiers.

Les fichiers multimédias sont copiés dans le sous-dossier `avnotes/` du dossier de destination.
