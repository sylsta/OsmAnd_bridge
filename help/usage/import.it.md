# Importare i dati

Aprite la finestra di importazione con l'icona **OsmAnd** della barra degli strumenti, oppure con
**Plugin → OsmAnd bridge → Importa tracce, preferiti, itinerario e note AV**.

**OK** diventa disponibile quando la sorgente è valida, la cartella di destinazione esiste e almeno una
traccia è selezionata o una casella spuntata.

## Da una cartella locale

Scegliete **Directory locale** e selezionate la **cartella dei dati di OsmAnd** copiata sul computer:
quella che contiene `itinerary.gpx`, `tracks/`, `favorites/` e `avnotes/`. Sul telefono è di solito
`Android/media/net.osmand.plus/files` (o `net.osmand` per la versione gratuita), nella memoria interna
o sulla scheda SD.

Appena viene scelta una cartella valida, la finestra elenca le tracce (con quelle registrate selezionate) e spunta le caselle dei
dati trovati.

## Dal telefono (MTP)

Scegliete **Dispositivo Android**. La prima volta, un avviso ricorda che l'accesso MTP può essere
instabile e, in rari casi, far chiudere QGIS; spuntate **Non mostrare più questo messaggio** per
nasconderlo.

1. Scegliete il telefono nell'elenco. **↻** (*Aggiorna elenco dispositivi*) aggiorna l'elenco dopo aver
   collegato il telefono.
2. Fate clic sul pulsante *Cerca file OsmAnd*. Un secondo avviso ricorda che la copia può richiedere
   diversi minuti.

### Come viene trovata la cartella di OsmAnd

OsmAnd salva i suoi dati in posti diversi a seconda della versione di Android, della versione di OsmAnd
e della sua impostazione *cartella di archiviazione dei dati*. Il plugin cerca quindi, su ogni memoria
del telefono (memoria interna, scheda SD), nelle cartelle delle applicazioni:

```
Android/data/net.osmand*/files
Android/media/net.osmand*/files
Android/obb/net.osmand*/files
```

Tutte le varianti di OsmAnd sono riconosciute (`net.osmand`, `net.osmand.plus`…). Una cartella è
mantenuta solo se contiene `itinerary.gpx`: OsmAnd riscrive questo file nella sua cartella dei dati
attiva a ogni avvio, anche senza alcun marcatore.

Se vengono trovate più cartelle di OsmAnd (per esempio dopo aver cambiato la cartella di archiviazione
in OsmAnd, o con OsmAnd e OsmAnd+ installati), un elenco mostra ogni cartella, ciò che contiene e il suo
ultimo utilizzo (data del suo `itinerary.gpx`). La cartella usata più di recente è preselezionata.
Scegliete la cartella da importare, oppure annullate.

### Copia

Su Linux e Windows, il plugin copia `favorites/` e `itinerary.gpx` dal telefono in una cartella
temporanea, e si limita a elencare `tracks/` e `avnotes/`: la finestra mostra le tracce del telefono, e
solo le tracce selezionate e le note audiovisive localizzate vengono copiate, al momento
dell'importazione. Una traccia di cui il telefono non fornisce la data viene copiata subito per leggerla.
Su macOS, il telefono montato da MacDroid viene letto direttamente.

!!! warning "Pazienza"
    L'MTP è lento, soprattutto su Linux: la ricerca sul telefono richiede tempo, così come la copia di
    molte foto o video durante l'importazione. Se la copia non riesce, copiate la cartella di OsmAnd sul
    computer con il gestore di file e usate **Directory locale**.

## Avviare l'importazione

Selezionate le tracce da importare (pulsanti *Seleziona tutto* e *Cancella selezione* accanto alla
tabella; le colonne si possono ordinare), spuntate gli altri dati, scegliete la cartella di destinazione
e fate clic su **OK**.

Sotto la tabella, **Importare i punti della traccia** può essere tolta per importare solo le linee delle
tracce, senza i layer delle posizioni registrate (un punto per posizione GPS, con ora, quota, velocità…):
GeoPackage e progetto sono più leggeri. La scelta viene mantenuta per le importazioni successive.

L'importazione si svolge in background: QGIS resta utilizzabile. Una barra di avanzamento nella barra dei
messaggi, e l'attività nella barra di stato, ne mostrano l'avanzamento. **Annulla** la interrompe dopo il
file in corso; i layer già importati vengono mantenuti. Si esegue una sola importazione alla volta.

Se un file non può essere importato, l'importazione prosegue con gli altri. Un messaggio finale elenca i
file non importati; il registro di QGIS (**Visualizza → Pannelli → Messaggi di log**, scheda
*OsmAnd bridge*) ne indica la causa.

Vedete [Dati importati](data.md) per ciò che viene letto in ogni file e
[Risultato in QGIS](result.md) per ciò che viene creato.
