---
hide:
  - navigation
---

# OsmAnd bridge

![Logo di OsmAnd bridge](assets/OsmAnd_logo.png){ align=right width=96 }

**OsmAnd bridge** è un plugin di QGIS che porta in QGIS i dati raccolti sul campo con
[OsmAnd](https://osmand.net/) su un telefono Android: tracce (registrate, pianificate o importate), preferiti, itinerario
(marcatori della mappa) e note audio, video e foto.

Il plugin legge i dati direttamente dal telefono collegato via USB, oppure da una copia della cartella
di OsmAnd sul computer. I dati geografici sono salvati in un unico file **GeoPackage**; le note audio,
video e foto sono copiate nel loro formato originale e posizionate sulla mappa.

[Guida rapida](quickstart.md){ .md-button .md-button--primary }
[Installazione](install.md){ .md-button }

## Cosa viene importato

| Dati OsmAnd | Posizione nella cartella di OsmAnd | Risultato in QGIS |
|---|---|---|
| Tracce GPX | `tracks/rec/` (registrate) e le altre cartelle di `tracks/` (percorsi pianificati, tracce importate…) | Tracce, punti della traccia, punti di passaggio… |
| Preferiti | `favorites/favorites.gpx`, `favorites/favorites-<gruppo>.gpx` | Un layer per gruppo di preferiti |
| Itinerario (marcatori della mappa) | `itinerary.gpx` | Layer dell'itinerario |
| Note audio, video e foto | `avnotes/` | Layer di punti audio, video e foto |

I dettagli sono in [Dati importati](usage/data.md).

## Funzionalità principali

- Connessione diretta al telefono (MTP) su Linux, Windows e macOS, oppure importazione da una cartella
  locale.
- Ricerca automatica della cartella dei dati di OsmAnd sul telefono, qualunque siano la memoria e la
  versione di OsmAnd (OsmAnd, OsmAnd+).
- Tutto in un unico GeoPackage, layer ordinati in gruppi, mappa centrata sui dati importati.
- Anteprima delle foto nei suggerimenti della mappa, azione «Apri file» per le note audio, video e foto.
- QGIS 3.22 e successivi, e QGIS 4; interfaccia in arabo, cinese, francese, greco, inglese, italiano,
  portoghese, russo e spagnolo.

!!! note "iPhone"
    È supportato solo OsmAnd su **Android**. Se volete il supporto per iOS, sentitevi liberi di prestare
    un iPhone all'autore :)

## Link

- Pagina del plugin: [plugins.qgis.org](https://plugins.qgis.org/plugins/OsmAnd_bridge/)
- Codice sorgente: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge) (copia su
  [GitHub](https://github.com/sylsta/OsmAnd_bridge))
- Segnalazioni e proposte: [issue tracker](https://github.com/sylsta/OsmAnd_bridge/issues)

## Come citare

Se utilizzate questo plugin in un lavoro scientifico, citate:

> Sylvain Théry, « OsmAnd Bridge »: un plugin per QGIS 3/4 che importa tracce, preferiti, itinerari e
> note AV da OsmAnd su dispositivi Android. <https://doi.org/10.13140/RG.2.2.25138.16325>

## Crediti

- Autore: Sylvain Théry, CNRS, UMR 5281 ART-Dev. Licenza: GNU GPL v3.
- L'icona del plugin proviene da OsmAnd ed è distribuita con licenza Creative Commons
  Attribuzione - Non commerciale - Non opere derivate.
- Su Windows l'accesso MTP usa il pacchetto [comtypes](https://pypi.org/project/comtypes/), che il
  plugin può installare per voi con codice ripreso dal plugin [eqip](https://github.com/automaps/eqip).
- Su macOS l'accesso al telefono passa da [MacDroid](https://www.macdroid.app/).
- Posizione delle note AV: link brevi di OpenStreetMap, secondo l'algoritmo
  [OSM shortlink](https://wiki.openstreetmap.org/wiki/Shortlink).
