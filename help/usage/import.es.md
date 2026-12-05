# Importar datos

Abra la ventana de importación con el icono **OsmAnd** de la barra de herramientas, o con
**Complementos → OsmAnd bridge → Importar trazas, favoritos, itinerario y notas AV**.

**Aceptar** se activa cuando la fuente es válida, la carpeta de destino existe y al menos una traza
está seleccionada o una casilla marcada.

## Desde una carpeta local

Elija **Directorio local** y seleccione la **carpeta de datos de OsmAnd** copiada en su ordenador: la
que contiene `itinerary.gpx`, `tracks/`, `favorites/` y `avnotes/`. En el teléfono suele ser
`Android/media/net.osmand.plus/files` (o `net.osmand` para la versión gratuita), en la memoria interna
o en la tarjeta SD.

En cuanto se elige una carpeta válida, la ventana lista las trazas (con las grabadas seleccionadas) y marca las casillas de los
datos encontrados.

## Desde el teléfono (MTP)

Elija **Dispositivo Android**. La primera vez, una advertencia recuerda que el acceso MTP puede ser
inestable y, en casos raros, hacer que QGIS se cierre; marque **No mostrar este mensaje de nuevo** para
ocultarla.

1. Elija su teléfono en la lista. **↻** (*Actualizar lista de dispositivos*) actualiza la lista tras
   conectar el teléfono.
2. Haga clic en el botón *Buscar archivos OsmAnd*. Una segunda advertencia recuerda que la copia puede
   tardar varios minutos.

### Cómo se encuentra la carpeta de OsmAnd

OsmAnd guarda sus datos en un lugar distinto según la versión de Android, la versión de OsmAnd y su
ajuste de *carpeta de almacenamiento de datos*. Por eso el complemento busca, en cada almacenamiento del
teléfono (memoria interna, tarjeta SD), en las carpetas de las aplicaciones:

```
Android/data/net.osmand*/files
Android/media/net.osmand*/files
Android/obb/net.osmand*/files
```

Se reconocen todas las variantes de OsmAnd (`net.osmand`, `net.osmand.plus`…). Una carpeta solo se
conserva si contiene `itinerary.gpx`: OsmAnd reescribe este archivo en su carpeta de datos activa en
cada inicio, aunque no haya ningún marcador.

Si se encuentran varias carpetas de OsmAnd (por ejemplo tras cambiar la carpeta de almacenamiento en
OsmAnd, o con OsmAnd y OsmAnd+ instalados), una lista muestra cada carpeta, lo que contiene y su último
uso (fecha de su `itinerary.gpx`). La carpeta usada más recientemente está preseleccionada. Elija la
carpeta que desea importar, o cancele.

### Copia

En Linux y Windows, el complemento copia `favorites/` e `itinerary.gpx` del teléfono a una carpeta
temporal, y solo lista `tracks/` y `avnotes/`: la ventana muestra las trazas del teléfono, y solo las
trazas seleccionadas y las notas audiovisuales localizadas se copian, al lanzar la importación. Una traza
cuya fecha no proporciona el teléfono se copia enseguida para leerla. En macOS, el teléfono montado por
MacDroid se lee directamente.

!!! warning "Paciencia"
    El MTP es lento, sobre todo en Linux: la búsqueda en el teléfono lleva tiempo, al igual que la copia
    de muchas fotos o vídeos durante la importación. Si la copia falla, copie la carpeta de OsmAnd en el
    ordenador con su gestor de archivos y use **Directorio local**.

## Lanzar la importación

Seleccione las trazas que desea importar (botones *Seleccionar todo* y *Borrar selección* junto a la
tabla; las columnas se pueden ordenar), marque los demás datos, elija la carpeta de destino y haga clic
en **Aceptar**.

Bajo la tabla, **Importar los puntos de traza** puede desmarcarse para importar solo las líneas de las
trazas, sin las capas de las posiciones registradas (un punto por posición GPS, con hora, altitud,
velocidad…): el GeoPackage y el proyecto son más ligeros. La elección se conserva para las siguientes
importaciones.

La importación se ejecuta en segundo plano: QGIS sigue siendo utilizable. Una barra de progreso en la
barra de mensajes, y la tarea en la barra de estado, muestran su avance. **Cancelar** la detiene tras el
archivo en curso; las capas ya importadas se conservan. Solo se ejecuta una importación a la vez.

Si un archivo no se puede importar, la importación continúa con los demás. Un mensaje final lista los
archivos fallidos; el registro de QGIS (**Ver → Paneles → Mensajes de registro**, pestaña
*OsmAnd bridge*) indica la causa.

Vea [Datos importados](data.md) para lo que se lee en cada archivo y
[Resultado en QGIS](result.md) para lo que se crea.
