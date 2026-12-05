# Dati importati

## Tracce

La tabella elenca tutti i file GPX della cartella `tracks/` di OsmAnd e delle sue sottocartelle: prima le
tracce registrate da OsmAnd in `tracks/rec/` (comprese le sottocartelle mensili come `tracks/rec/2026-12/…`,
create quando OsmAnd archivia le tracce per mese), poi le altre tracce: percorsi pianificati con OsmAnd,
tracce importate, cartelle vostre. Per ogni traccia mostra il percorso dentro `tracks/` (ad esempio
`rec/2026-12/2026-12-05_16-55_Sat.gpx` o `Hiking/Pic_Saint-Loup.gpx`), la dimensione e la data dell'ultima
modifica. Le tracce registrate sono selezionate per impostazione predefinita; selezionate le altre che
volete con <kbd>Ctrl</kbd>+clic o <kbd>Maiusc</kbd>+clic.

Le tracce già importate nel progetto corrente sono in grigio, con il suggerimento *Già importata in questo
progetto*, e non sono selezionate per impostazione predefinita: una nuova importazione dallo stesso
telefono seleziona solo le tracce nuove. Possono comunque essere selezionate a mano.

Ogni file GPX può contenere diversi tipi di oggetti. Viene creato un layer per ogni tipo non vuoto:

| Contenuto GPX | Nome del layer | Gruppo |
|---|---|---|
| Punti di passaggio | `<file>_waypoints` | Punti di passaggio |
| Percorsi | `<file>_routes` | Percorsi |
| Tracce | `<file>_tracks` | Tracce |
| Punti del percorso | `<file>_route_points` | Punti del percorso |
| Punti della traccia | `<file>_track_points` | Punti della traccia |

Per una traccia registrata, i layer prendono il nome del file (`2026-12-05_16-55_Sat_tracks`). Per le altre
tracce, il nome contiene anche le loro cartelle (`Hiking_Pic_Saint-Loup_tracks`), così due file con lo
stesso nome in cartelle diverse non si sovrascrivono; se un nome è già usato, viene aggiunto `_2`, `_3`…

## Preferiti

La casella **Preferiti** è disponibile quando la cartella `favorites/` contiene file di preferiti. Le
versioni recenti di OsmAnd salvano un file per gruppo di preferiti:

- `favorites.gpx`: preferiti senza gruppo;
- `favorites-<gruppo>.gpx`: un file per gruppo, per esempio `favorites-Restaurants.gpx`;
- `favourites.gpx`: vecchio nome, ancora letto.

Ogni file è importato nei propri layer (per esempio `favorites-Restaurants_waypoints`), tutti nel gruppo
**Preferiti**.

Se questi preferiti sono già nel progetto corrente con lo stesso contenuto, la casella non è spuntata
(suggerimento *Già importata in questo progetto*). I preferiti modificati nel frattempo vengono importati
di nuovo.

## Itinerario

`itinerary.gpx` contiene i **marcatori della mappa** di OsmAnd. I suoi layer vanno nel gruppo
**Itinerario**. OsmAnd riscrive questo file a ogni avvio, quindi spesso è vuoto: in quel caso non viene
creato nulla.

Se lo stesso itinerario è già nel progetto corrente, la casella non è spuntata.

## Dati propri di OsmAnd

OsmAnd salva i propri dati nei file GPX: velocità dei punti della traccia, colore, icona e indirizzo dei
preferiti, colore e spessore delle tracce… Questi valori sono conservati in campi il cui nome inizia con
`osmand_` (`osmand_speed`, `osmand_color`, `osmand_icon`, `osmand_address`…), anche quando compaiono solo
molto avanti nel file.

I colori e gli spessori scelti in OsmAnd vengono usati dai simboli: colore (`osmand_color`) delle tracce,
dei preferiti e dei marcatori, spessore (`osmand_width`) delle tracce. Vengono letti su ogni traccia, o
per l'intero file GPX quando OsmAnd li indica a quel livello. Gli spessori sono convertiti in millimetri:
sottile 0,4, medio 0,8, spesso 1,4, spessore personalizzato 0,15 mm per pixel. Gli elementi senza colore
né spessore mantengono lo stile predefinito.

## Note audio, video e foto

La casella **Note audiovisive** è disponibile quando `avnotes/` contiene file multimediali. Sono
importati i tipi di file riconosciuti da OsmAnd:

| Tipo | Estensioni | Layer |
|---|---|---|
| Audio | `3gp`, `3gpp`, `3ga`, `mp3`, `m4a`, `aac`, `wav`, `ogg`, `oga`, `opus`, `amr` | Note audio |
| Video | `mp4`, `m4v`, `mov`, `avi`, `mkv`, `webm` | Note video |
| Foto | `jpg`, `jpeg`, `png`, `gif`, `webp`, `bmp`, `heic`, `heif`, `svg`, `tif`, `tiff` | Note fotografiche |

### Posizione di una nota

OsmAnd non salva la posizione nel file multimediale: la codifica nel **nome del file**, come link breve
di OpenStreetMap (8 caratteri seguiti da `--`, precisione di circa 1-2 m). Sono letti entrambi i formati
di nome usati da OsmAnd:

| Formato | Esempio |
|---|---|
| Attuale: `<Tipo>_<data>_<link breve>[_<n>].<ext>` | `Photo_2026-12-05_16-55-00_xVygQgkE--.jpg` |
| Precedente: `<link breve>.<n>.<ext>` | `xVygQgkE--.1.jpg` |

Viene riconosciuta anche una descrizione aggiunta in OsmAnd davanti al nome, per esempio
`Mon rond-point xVygQgkE--.1.jpg`. È salvata nel campo `description`; la data della nota (solo nel
formato attuale) nel campo `date`.

!!! note "Note senza posizione"
    Una nota presa senza posizione GPS non ha link breve nel nome (per esempio
    `Audio_2026-12-05_16-55-00.3gp`). Non può essere posizionata sulla mappa: non viene importata e un
    avviso elenca questi file.

I file multimediali sono copiati nella sottocartella `avnotes/` della cartella di destinazione.

Le note audiovisive già presenti nel progetto corrente non vengono importate di nuovo: solo quelle nuove
(il suggerimento della casella ne indica il numero). Se non ci sono note nuove, la casella non è spuntata.
