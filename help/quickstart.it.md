# Guida rapida

Questo esempio importa tutti i dati di un telefono collegato via USB.

1. **Collegate il telefono**, sbloccatelo e scegliete **Trasferimento file** nella notifica USB.
2. In QGIS, fate clic sull'icona **OsmAnd** della barra degli strumenti, oppure su **Plugin → OsmAnd
   bridge → Importa tracce, preferiti, itinerario e note AV**.
3. Scegliete **Dispositivo Android**. Leggete l'avviso sull'accesso MTP, poi scegliete il telefono
   nell'elenco (il pulsante **↻** *Aggiorna elenco dispositivi* aggiorna l'elenco).
4. Fate clic sul pulsante *Cerca file OsmAnd* accanto all'elenco. Il plugin cerca la cartella di OsmAnd
   sul telefono e copia i dati. Se trova più cartelle di OsmAnd, sceglietene una nell'elenco: quella
   usata più di recente è preselezionata.
5. Nella finestra, le tracce registrate sono selezionate (anche le altre tracce di `tracks/` sono elencate:
   selezionate quelle che volete) e le caselle **Preferiti**, **Itinerario** e **Note audiovisive** sono
   spuntate quando questi dati esistono. Togliete la spunta a ciò che non volete.
6. **Scegliete la cartella di destinazione** sul computer, poi fate clic su **OK**.

Alla fine, i layer sono ordinati in gruppi nel pannello **Layer**, la mappa è centrata sui dati
importati e un messaggio annuncia la fine dell'importazione.

!!! tip "Senza collegare il telefono"
    Copiate la cartella dei dati di OsmAnd sul computer (quella che contiene `itinerary.gpx`, `tracks/`,
    `favorites/` e `avnotes/`), scegliete **Directory locale** al passo 3 e selezionate quella cartella.

Poi: [come funziona l'importazione](usage/import.md) e [cosa ottenete in QGIS](usage/result.md).
