# Installazione

## Requisiti

| Software | Versione |
|---|---|
| QGIS | 3.22 o successiva (Qt5), oppure QGIS 4 (Qt6) |
| OsmAnd | OsmAnd o OsmAnd+ su Android |
| Sistema | Linux, Windows o macOS |

## Installare il plugin

1. In QGIS, aprite **Plugin → Gestisci e installa plugin…**.
2. Nella scheda **Tutti**, cercate **OsmAnd bridge**.
3. Fate clic su **Installa plugin**.

Il plugin aggiunge un'icona di OsmAnd alla barra degli strumenti e una voce **OsmAnd bridge** al menu
**Plugin**.

## Collegare il telefono

Importare da una cartella copiata sul computer non richiede altro. Per leggere i dati direttamente dal
telefono collegato via USB (protocollo MTP), verificate di cosa ha bisogno il vostro sistema:

=== "Linux"

    Il plugin usa il servizio MTP del vostro ambiente desktop, rilevato automaticamente:

    - **KDE Plasma**: KIO (`kioclient5`), installato con Plasma;
    - **GNOME, Xfce, Cinnamon…**: gvfs (`gio`), con il modulo MTP di gvfs (pacchetto `gvfs-backends`
      su Debian e Ubuntu, `gvfs-mtp` su Fedora e Arch).

    La copia dal telefono è lenta via MTP: prevedete diversi minuti per molti dati.

=== "Windows"

    Il plugin usa l'API Windows Portable Devices tramite il pacchetto Python **comtypes**.

    Se comtypes manca, il plugin propone di installarlo all'apertura della finestra di importazione.
    Riavviate poi QGIS. Se l'installazione automatica fallisce, aprite **OSGeo4W Shell** ed eseguite:

    ```
    pip install comtypes
    ```

=== "macOS"

    Installate [MacDroid](https://www.macdroid.app/) (la versione gratuita è sufficiente). MacDroid monta
    il telefono come un disco: il plugin legge allora i file direttamente, senza copiarli. Il plugin
    avvia MacDroid se necessario.

Sul telefono:

- sbloccate lo schermo;
- nella notifica USB, scegliete **Trasferimento file** (MTP);
- se il debug USB (ADB) è attivo e il telefono non viene trovato, disattivatelo.

## Aggiornamenti e disinstallazione

Gli aggiornamenti sono proposti dal gestore dei plugin di QGIS. Per rimuovere il plugin, usate
**Disinstalla plugin** nella stessa finestra. Le impostazioni del plugin sono conservate nel vostro
profilo QGIS; usate [Ripristina impostazioni salvate](usage/settings.md) per cancellarle.
