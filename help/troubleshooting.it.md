# Risoluzione dei problemi

## Il pulsante OK resta disattivato

Verificate che:

- la sorgente sia valida: è stata eseguita la ricerca su un telefono, oppure la cartella scelta è la
  cartella dei dati di OsmAnd;
- la cartella di destinazione esista;
- almeno una traccia sia selezionata, oppure una delle caselle **Preferiti**, **Itinerario**,
  **Note audiovisive** sia spuntata.

## Nessun telefono trovato

- Controllate il cavo USB, sbloccate il telefono e scegliete **Trasferimento file** nella notifica USB.
- Fate clic su **↻** per aggiornare l'elenco. Scollegare e ricollegare il telefono spesso aiuta.
- Disattivate il debug USB (ADB) sul telefono.
- Linux: verificate che il servizio MTP del desktop sia installato (vedete [Installazione](install.md)).
- Windows: verificate che il telefono compaia in Esplora file; il registro di QGIS (scheda *OsmAnd
  bridge*) indica la causa di un errore di accesso.
- macOS: verificate che MacDroid sia installato e veda il telefono.

## I file di OsmAnd non vengono trovati sul telefono

Il plugin mantiene solo le cartelle che contengono `itinerary.gpx`; avviate OsmAnd una volta sul
telefono perché lo crei. Se OsmAnd usa una cartella di archiviazione personalizzata, o se la ricerca
continua a fallire, copiate la cartella dei dati di OsmAnd sul computer e usate **Directory locale**.

## Vengono proposte più cartelle di OsmAnd

Succede dopo aver cambiato la cartella di archiviazione in OsmAnd, o con OsmAnd e OsmAnd+ installati. La
data mostrata è l'ultimo utilizzo della cartella da parte di OsmAnd: la più recente è di solito quella
giusta.

## QGIS sembra bloccato durante la copia

Le copie MTP sono lente, soprattutto con i video. Attendete la fine. Se QGIS si chiude, copiate la
cartella di OsmAnd con il gestore di file e usate **Directory locale**.

## Un file non è stato importato

L'importazione prosegue con gli altri file ed elenca gli errori alla fine. La causa è scritta nel
registro di QGIS: **Visualizza → Pannelli → Messaggi di log**, scheda *OsmAnd bridge*. Allegatelo alla
vostra [segnalazione](https://github.com/sylsta/OsmAnd_bridge/issues).

## Manca una nota AV

Le note prese senza posizione GPS non hanno la posizione nel nome del file e non vengono importate: sono
elencate in un avviso alla fine dell'importazione.

## L'anteprima delle foto non compare

Attivate i suggerimenti della mappa (**Visualizza → Mostra suggerimenti mappa**) e verificate che la foto
sia ancora nella sottocartella `avnotes/` della cartella di destinazione: il campo `full_path` indica la
posizione attesa.

## Messaggi nascosti

**Plugin → OsmAnd bridge → Ripristina impostazioni salvate** mostra di nuovo i messaggi nascosti.

## Compatibilità

| | Linux | Windows | macOS |
|---|---|---|---|
| QGIS 3.22 – 3.x | ✅ | ✅ | ✅ (MacDroid) |
| QGIS 4.x | ✅ | ✅ | ✅ (MacDroid) |

Sono supportati OsmAnd e OsmAnd+ su Android; iOS no.
