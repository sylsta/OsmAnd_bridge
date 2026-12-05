# Importer les données

Ouvrez la fenêtre d'import avec l'icône **OsmAnd** de la barre d'outils, ou **Extensions → OsmAnd
bridge → Import de traces, favoris, marques et notes audios, vidéos et photos**.

```
┌──────────────────────────────────────────────────────────────┐
│  Importer depuis : ◉ un appareil Android ○ un répertoire local│
│  [ liste des téléphones ▾ ] [↻] [recherche]  ou  [ dossier ] │
│                                                              │
│  Sélectionnez la ou les traces à télécharger :               │
│  ┌──────────────────────────────────────┐  [✓] [✗]           │
│  │ Nom              │ Taille │ Modifié  │                    │
│  └──────────────────────────────────────┘                    │
│  ☑ Importer les points de trace (un point par position GPS)  │
│  Sélectionnez les couches de points à télécharger :          │
│  ☑ Favoris    ☑ Itinéraire    ☑ Notes audiovisuelles         │
│                                                              │
│  Choisissez le dossier de destination sur votre ordinateur : │
│  [ …………………………………………………………… ]  [ … ]                      │
│                                          [Annuler]  [ OK ]   │
└──────────────────────────────────────────────────────────────┘
```

**OK** devient disponible quand la source est valide, que le dossier de destination existe et qu'au
moins une trace est sélectionnée ou une case cochée.

## Depuis un dossier local

Choisissez **un répertoire local** et sélectionnez le **dossier de données d'OsmAnd** copié sur votre
ordinateur : celui qui contient `itinerary.gpx`, `tracks/`, `favorites/` et `avnotes/`. Sur le
téléphone, c'est en général `Android/media/net.osmand.plus/files` (ou `net.osmand` pour la version
gratuite), dans la mémoire interne ou sur la carte SD.

Dès qu'un dossier valide est choisi, la fenêtre liste les traces (les traces enregistrées sélectionnées) et coche les cases des
données trouvées.

## Depuis le téléphone (MTP)

Choisissez **un appareil Android**. La première fois, un avertissement rappelle que l'accès MTP peut
être instable et, dans de rares cas, faire planter QGIS ; cochez **Ne plus afficher ce message** pour
le masquer.

1. Choisissez votre téléphone dans la liste. **↻** (*Rafraîchir la liste des appareils*) actualise la
   liste après avoir branché le téléphone.
2. Cliquez sur le bouton *Recherche des fichiers OsmAnd*. Un second avertissement rappelle que la copie
   peut prendre plusieurs minutes.

### Comment le dossier OsmAnd est trouvé

OsmAnd range ses données à des endroits différents selon la version d'Android, la version d'OsmAnd et
son réglage de *dossier de stockage des données*. L'extension cherche donc, sur chaque espace de
stockage du téléphone (mémoire interne, carte SD), dans les dossiers des applications :

```
Android/data/net.osmand*/files
Android/media/net.osmand*/files
Android/obb/net.osmand*/files
```

Toutes les variantes d'OsmAnd sont reconnues (`net.osmand`, `net.osmand.plus`…). Un dossier n'est
retenu que s'il contient `itinerary.gpx` : OsmAnd réécrit ce fichier dans son dossier de données actif
à chaque démarrage, même sans aucun marqueur de carte.

Si plusieurs dossiers OsmAnd sont trouvés (par exemple après un changement de dossier de stockage dans
OsmAnd, ou avec OsmAnd et OsmAnd+ installés), une liste affiche chaque dossier, ce qu'il contient et sa
dernière utilisation (date de son `itinerary.gpx`). Le dossier utilisé le plus récemment est
présélectionné. Choisissez le dossier à importer, ou annulez.

### Copie

Sous Linux et Windows, l'extension copie `favorites/` et `itinerary.gpx` du téléphone vers un dossier
temporaire, et se contente de lister `tracks/` et `avnotes/` : la fenêtre affiche les traces du téléphone,
et seules les traces sélectionnées et les notes AV localisées sont copiées, au moment de l'import. Une
trace dont le téléphone ne donne pas la date est copiée tout de suite pour la lire. Sous macOS, le
téléphone monté par MacDroid est lu directement.

!!! warning "Patience"
    Le MTP est lent, surtout sous Linux : la recherche sur le téléphone prend du temps, tout comme la
    copie de nombreuses photos ou vidéos pendant l'import. Si la copie échoue, copiez le dossier OsmAnd
    sur votre ordinateur avec votre gestionnaire de fichiers et utilisez **un répertoire local**.

## Lancer l'import

Sélectionnez les traces à importer (boutons *Sélectionner tout* et *Effacer la sélection* à côté du
tableau ; les colonnes peuvent être triées), cochez les autres données, choisissez le dossier de
destination et cliquez sur **OK**.

Sous le tableau, **Importer les points de trace** peut être décochée pour n'importer que les lignes des
traces, sans les couches des positions enregistrées (un point par position GPS, avec heure, altitude,
vitesse…) : le GeoPackage et le projet sont plus légers. Le choix est conservé pour les imports suivants.

L'import se déroule en arrière-plan : QGIS reste utilisable. Une barre de progression dans la barre de
messages, et la tâche dans la barre d'état, montrent son avancement. **Annuler** l'arrête après le fichier
en cours ; les couches déjà importées sont conservées. Un seul import à la fois.

Si un fichier ne peut pas être importé, l'import continue avec les autres. Un message final liste les
fichiers en échec ; le journal de QGIS (**Vue → Panneaux → Journal des messages**, onglet
*OsmAnd bridge*) en donne la cause.

Voir [Données importées](data.md) pour ce qui est lu dans chaque fichier et
[Résultat dans QGIS](result.md) pour ce qui est créé.
