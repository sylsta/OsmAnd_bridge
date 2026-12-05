# Données importées

## Traces

Le tableau liste tous les fichiers GPX du dossier `tracks/` d'OsmAnd et de ses sous-dossiers : d'abord les
traces enregistrées par OsmAnd dans `tracks/rec/` (y compris les sous-dossiers mensuels comme
`tracks/rec/2026-12/…`, créés quand OsmAnd range les traces par mois), puis les autres traces : itinéraires
planifiés avec OsmAnd, traces importées, vos propres dossiers. Pour chaque trace, il affiche son chemin dans
`tracks/` (par exemple `rec/2026-12/2026-12-05_16-55_Sat.gpx` ou `Hiking/Pic_Saint-Loup.gpx`), sa taille et
sa date de dernière modification. Les traces enregistrées sont sélectionnées par défaut ; sélectionnez les
autres traces voulues avec <kbd>Ctrl</kbd>+clic ou <kbd>Maj</kbd>+clic.

Les traces déjà importées dans le projet courant sont grisées, avec l'infobulle *Déjà importée dans ce
projet*, et ne sont pas sélectionnées par défaut : un nouvel import depuis le même téléphone ne
sélectionne que les nouvelles traces. Elles restent sélectionnables à la main.

Chaque fichier GPX peut contenir plusieurs sortes d'objets. Une couche est créée pour chaque sorte non
vide :

| Contenu GPX | Nom de la couche | Groupe |
|---|---|---|
| Waypoints | `<fichier>_waypoints` | Waypoints |
| Routes | `<fichier>_routes` | Routes |
| Traces | `<fichier>_tracks` | Traces |
| Points de route | `<fichier>_route_points` | Points de route |
| Points de trace | `<fichier>_track_points` | Points de trace |

Pour une trace enregistrée, les couches portent le nom du fichier (`2026-12-05_16-55_Sat_tracks`). Pour les
autres traces, le nom contient aussi leurs dossiers (`Hiking_Pic_Saint-Loup_tracks`), pour que deux fichiers
de même nom rangés dans des dossiers différents ne s'écrasent pas ; si un nom est déjà pris, `_2`, `_3`… est
ajouté.

## Favoris

La case **Favoris** est disponible quand le dossier `favorites/` contient des fichiers de favoris. Les
versions récentes d'OsmAnd enregistrent un fichier par groupe de favoris :

- `favorites.gpx` : les favoris sans groupe ;
- `favorites-<groupe>.gpx` : un fichier par groupe, par exemple `favorites-Restaurants.gpx` ;
- `favourites.gpx` : ancien nom, toujours lu.

Chaque fichier est importé dans ses propres couches (par exemple `favorites-Restaurants_waypoints`),
toutes dans le groupe **Favoris**.

Si ces favoris sont déjà dans le projet courant avec le même contenu, la case n'est pas cochée (infobulle
*Déjà importée dans ce projet*). Des favoris modifiés depuis sont réimportés.

## Itinéraire

`itinerary.gpx` contient les **marqueurs de carte** d'OsmAnd. Ses couches vont dans le groupe
**Itinéraire**. OsmAnd réécrit ce fichier à chaque démarrage, il est donc souvent vide : rien n'est
créé dans ce cas.

Si le même itinéraire est déjà dans le projet courant, la case n'est pas cochée.

## Données propres à OsmAnd

OsmAnd enregistre ses propres données dans les fichiers GPX : vitesse des points de trace, couleur, icône et
adresse des favoris, couleur et épaisseur des traces… Ces valeurs sont conservées dans des champs dont le
nom commence par `osmand_` (`osmand_speed`, `osmand_color`, `osmand_icon`, `osmand_address`…), même quand
elles n'apparaissent que loin dans le fichier.

Les couleurs et épaisseurs choisies dans OsmAnd sont reprises par les symboles : couleur (`osmand_color`)
des traces, des favoris et des marqueurs, épaisseur (`osmand_width`) des traces. Elles sont lues sur
chaque trace, ou pour tout le fichier GPX quand OsmAnd les donne à ce niveau. Les épaisseurs sont
converties en millimètres : fine 0,4, moyenne 0,8, épaisse 1,4, épaisseur personnalisée 0,15 mm par pixel.
Les objets sans couleur ni épaisseur gardent le style par défaut.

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

Les notes AV déjà présentes dans le projet courant ne sont pas réimportées : seules les nouvelles le sont
(l'infobulle de la case donne leur nombre). S'il n'y a aucune nouvelle note, la case n'est pas cochée.
