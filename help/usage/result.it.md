# Risultato in QGIS

## File creati

```
<cartella di destinazione>/
├── AAAAMMGG-HHhMMmSSs_OsmAnd_bridge.gpkg   ← tutti i layer importati
└── avnotes/                                ← copia delle note audio, video e foto
```

- Ogni importazione crea un nuovo **GeoPackage**, chiamato con la data e l'ora dell'importazione.
- I layer vengono aggiunti al progetto corrente, che **non viene salvato**: salvatelo quando volete. Se
  chiudete il progetto o ne aprite un altro durante l'importazione, l'importazione viene annullata e
  nulla viene aggiunto al nuovo progetto; i dati già scritti restano nel GeoPackage.
- Se il progetto è vuoto, il suo sistema di riferimento delle coordinate diventa **WGS 84
  (EPSG:4326)**, quello dei dati di OsmAnd. Il SR di un progetto che contiene già dei layer non viene
  modificato: QGIS riproietta al volo i layer importati.

## Layer e gruppi

```
📁 Sfondo mappa
   └── OpenStreetMap
📁 Note audiovisive
   ├── Note audio
   ├── Note video
   └── Note fotografiche
📁 Preferiti
   ├── favorites_waypoints
   └── favorites-Restaurants_waypoints
📁 Itinerario
📁 Tracce
   ├── 2026-12-05_16-55_Sat_tracks
   └── …
📁 Punti della traccia
📁 Punti di passaggio
```

- Sono creati solo i layer non vuoti.
- I gruppi già presenti nel progetto vengono riutilizzati, anche se li avete spostati in un altro
  gruppo: una seconda importazione aggiunge i suoi layer negli stessi gruppi. I nomi dei gruppi seguono
  la lingua di QGIS.
- Se il progetto non aveva layer, la mappa viene zoomata sui dati importati. Altrimenti il messaggio
  finale propone un pulsante **Zoom sui dati importati**: la mappa non si sposta mentre lavorate.
- Tracce, preferiti e marcatori mantengono il colore scelto in OsmAnd, e le tracce il loro spessore (vedi
  [Dati importati](data.md)).

## Note audio, video e foto

Ogni layer di note ha questi campi:

| Campo | Contenuto |
|---|---|
| `full_path` | Percorso assoluto del file multimediale copiato |
| `relative_path` | Percorso relativo alla cartella di destinazione (`./avnotes/…`) |
| `filename` | Nome del file |
| `type` | `audio`, `video` o `picture` |
| `x`, `y` | Longitudine e latitudine (WGS 84) |
| `description` | Descrizione aggiunta in OsmAnd, se presente |
| `date` | Data e ora della nota, se presenti nel nome del file |

I layer hanno:

- **simboli** per ogni tipo (altoparlante, videocamera, macchina fotografica);
- un'azione **Apri file** (tabella degli attributi, mappa o risultati dell'identificazione) che apre il
  file con l'applicazione predefinita del sistema;
- per le foto, un **suggerimento della mappa** che mostra la foto quando il mouse passa su un punto.
  Attivate i suggerimenti con **Visualizza → Mostra suggerimenti mappa**.

L'azione **Apri file** e il suggerimento delle foto cercano il file accanto al GeoPackage
(`relative_path`): funzionano ancora quando la cartella di destinazione viene spostata o copiata su un
altro computer, purché il GeoPackage e `avnotes/` restino insieme.

## Sfondo OpenStreetMap

Se è disponibile una connessione Internet, un layer di tasselli OpenStreetMap viene aggiunto al gruppo
**Sfondo mappa**, a meno che il progetto ne contenga già uno. Senza connessione viene mostrato un avviso
e l'importazione prosegue.
