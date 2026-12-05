---
hide:
  - navigation
---

# OsmAnd bridge

![Logo d'OsmAnd bridge](assets/OsmAnd_logo.png){ align=right width=96 }

**OsmAnd bridge** est une extension QGIS qui rapatrie dans QGIS les données collectées sur le terrain
avec [OsmAnd](https://osmand.net/) sur un téléphone Android : traces (enregistrées, planifiées ou importées), favoris, itinéraire
(marqueurs de carte) et notes audio, vidéo et photo.

L'extension lit les données directement sur le téléphone branché en USB, ou dans une copie du dossier
OsmAnd sur votre ordinateur. Les données géographiques sont enregistrées dans un seul fichier
**GeoPackage** ; les notes audio, vidéo et photo sont copiées dans leur format d'origine et placées sur
la carte.

[Prise en main](quickstart.md){ .md-button .md-button--primary }
[Installation](install.md){ .md-button }

## Ce qui est importé

| Données OsmAnd | Emplacement dans le dossier OsmAnd | Résultat dans QGIS |
|---|---|---|
| Traces GPX | `tracks/rec/` (enregistrées) et les autres dossiers de `tracks/` (itinéraires planifiés, traces importées…) | Traces, points de trace, waypoints… |
| Favoris | `favorites/favorites.gpx`, `favorites/favorites-<groupe>.gpx` | Une couche par groupe de favoris |
| Itinéraire (marqueurs de carte) | `itinerary.gpx` | Couches d'itinéraire |
| Notes audio, vidéo et photo | `avnotes/` | Couches de points audio, vidéo et photo |

Le détail est dans [Données importées](usage/data.md).

## Fonctionnalités

- Connexion directe au téléphone (MTP) sous Linux, Windows et macOS, ou import depuis un dossier local.
- Recherche automatique du dossier de données d'OsmAnd sur le téléphone, quels que soient le stockage
  et la version d'OsmAnd (OsmAnd, OsmAnd+).
- Tout dans un seul GeoPackage, couches rangées par groupes, carte zoomée sur les données importées.
- Aperçu des photos dans les info-bulles, action « Ouvrir le fichier » pour les notes audio, vidéo et
  photo.
- QGIS 3.22 et suivants, et QGIS 4 ; interface en anglais, arabe, chinois, espagnol, français, grec,
  italien, portugais et russe.

!!! note "iPhone"
    Seul OsmAnd sur **Android** est pris en charge. N'hésitez pas à prêter un iPhone à l'auteur si vous
    voulez la prise en charge d'iOS :)

## Liens

- Page de l'extension : [plugins.qgis.org](https://plugins.qgis.org/plugins/OsmAnd_bridge/)
- Code source : [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge) (copie sur
  [GitHub](https://github.com/sylsta/OsmAnd_bridge))
- Signaler un bug, proposer une fonctionnalité : [suivi des tickets](https://github.com/sylsta/OsmAnd_bridge/issues)

## Citer l'extension

Si vous utilisez cette extension dans un travail scientifique, merci de citer :

> Sylvain Théry, « OsmAnd Bridge » : une extension QGIS 3/4 qui importe des traces, favoris,
> itinéraires et notes AV depuis OsmAnd sur appareils Android. <https://doi.org/10.13140/RG.2.2.25138.16325>

## Crédits

- Auteur : Sylvain Théry, CNRS, UMR 5281 ART-Dev. Licence : GNU GPL v3.
- L'icône de l'extension vient d'OsmAnd et est sous licence Creative Commons
  Attribution - Pas d'utilisation commerciale - Pas de modification.
- Sous Windows, l'accès MTP utilise le paquet [comtypes](https://pypi.org/project/comtypes/), que
  l'extension peut installer pour vous grâce à du code repris de l'extension
  [eqip](https://github.com/automaps/eqip).
- Sous macOS, l'accès au téléphone passe par [MacDroid](https://www.macdroid.app/).
- Position des notes AV : liens courts OpenStreetMap, selon l'algorithme
  [OSM shortlink](https://wiki.openstreetmap.org/wiki/Shortlink).
