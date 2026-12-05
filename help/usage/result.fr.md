# Résultat dans QGIS

## Fichiers créés

```
<dossier de destination>/
├── AAAAMMJJ-HHhMMmSSs_OsmAnd_bridge.gpkg   ← toutes les couches importées
├── AAAAMMJJ-HHhMMmSSs_OsmAnd_bridge.qgz    ← projet QGIS, s'il n'était pas encore enregistré
└── avnotes/                                ← copie des notes audio, vidéo et photo
```

- Chaque import crée un nouveau **GeoPackage**, nommé d'après la date et l'heure de l'import.
- Les couches sont ajoutées au projet en cours. Si ce projet a déjà été enregistré, il est enregistré
  à nouveau ; sinon il est enregistré dans le dossier de destination, nommé d'après la date et l'heure
  de l'import.
- Si le projet est vide, son système de coordonnées de référence est défini en **WGS 84 (EPSG:4326)**,
  celui des données OsmAnd. Le SCR d'un projet qui contient déjà des couches n'est pas modifié : QGIS
  reprojette les couches importées à la volée.

## Couches et groupes

```
📁 Fond de carte
   └── OpenStreetMap
📁 Notes audiovisuelles
   ├── Notes audio
   ├── Notes vidéo
   └── Notes photo
📁 Favoris
   ├── favorites_waypoints
   └── favorites-Restaurants_waypoints
📁 Itinéraire
📁 Traces
   ├── 2026-12-05_16-55_Sat_tracks
   └── …
📁 Points de trace
📁 Waypoints
```

- Seules les couches non vides sont créées.
- Les groupes qui existent déjà dans le projet sont réutilisés, même si vous les avez déplacés dans un
  autre groupe : un second import ajoute ses couches dans les mêmes groupes. Les noms des groupes
  suivent la langue de QGIS.
- La carte est zoomée sur les données importées.
- Les traces, favoris et marqueurs gardent la couleur choisie dans OsmAnd, et les traces leur épaisseur
  (voir [Données importées](data.md)).

## Notes audio, vidéo et photo

Chaque couche de notes a ces champs :

| Champ | Contenu |
|---|---|
| `full_path` | Chemin absolu du fichier multimédia copié |
| `relative_path` | Chemin relatif au dossier de destination (`./avnotes/…`) |
| `filename` | Nom du fichier |
| `type` | `audio`, `video` ou `picture` |
| `x`, `y` | Longitude et latitude (WGS 84) |
| `description` | Description ajoutée dans OsmAnd, s'il y en a une |
| `date` | Date et heure de la note, si elle figure dans le nom du fichier |

Les couches ont :

- des **symboles** par type (haut-parleur, caméra, appareil photo) ;
- une action **Ouvrir le fichier** (table attributaire, carte ou résultats d'identification) qui ouvre
  le fichier avec l'application par défaut de votre système ;
- pour les photos, une **info-bulle** qui affiche la photo quand la souris survole un point. Activez les
  info-bulles avec **Vue → Afficher les info-bulles**.

## Fond OpenStreetMap

Si une connexion Internet est disponible, une couche de tuiles OpenStreetMap est ajoutée au groupe
**Fond de carte**, sauf si le projet en contient déjà une. Sans connexion, un avertissement s'affiche et
l'import continue.
