# Solución de problemas

## El botón Aceptar sigue desactivado

Compruebe que:

- la fuente es válida: se ha buscado en un teléfono, o la carpeta elegida es la carpeta de datos de
  OsmAnd;
- la carpeta de destino existe;
- al menos una traza está seleccionada, o una de las casillas **Favoritos**, **Itinerario**,
  **Notas audiovisuales** está marcada.

## No se encuentra ningún teléfono

- Compruebe el cable USB, desbloquee el teléfono y elija **Transferencia de archivos** en la
  notificación USB.
- Haga clic en **↻** para actualizar la lista. Desconectar y volver a conectar el teléfono suele ayudar.
- Desactive la depuración USB (ADB) en el teléfono.
- Linux: compruebe que el servicio MTP de su escritorio está instalado (vea [Instalación](install.md)).
- Windows: compruebe que el teléfono aparece en el Explorador de archivos; el registro de QGIS (pestaña
  *OsmAnd bridge*) indica la causa de un error de acceso.
- macOS: compruebe que MacDroid está instalado y ve el teléfono.

## No se encuentran los archivos de OsmAnd en el teléfono

El complemento solo conserva las carpetas que contienen `itinerary.gpx`; inicie OsmAnd una vez en el
teléfono para que lo cree. Si OsmAnd usa una carpeta de almacenamiento personalizada, o si la búsqueda
sigue fallando, copie la carpeta de datos de OsmAnd en su ordenador y use **Directorio local**.

## Se proponen varias carpetas de OsmAnd

Ocurre tras cambiar la carpeta de almacenamiento en OsmAnd, o con OsmAnd y OsmAnd+ instalados. La fecha
mostrada es el último uso de la carpeta por OsmAnd: la más reciente suele ser la correcta.

## QGIS parece bloqueado durante la copia

Las copias MTP son lentas, sobre todo con vídeos. Espere al final. Si QGIS se cierra, copie la carpeta
de OsmAnd con su gestor de archivos y use **Directorio local**.

## No se pudo importar un archivo

La importación continúa con los demás archivos y lista los fallos al final. La causa se escribe en el
registro de QGIS: **Ver → Paneles → Mensajes de registro**, pestaña *OsmAnd bridge*. Adjúntelo a su
[informe de error](https://github.com/sylsta/OsmAnd_bridge/issues).

## Falta una nota AV

Las notas tomadas sin posición GPS no tienen ubicación en su nombre de archivo y no se importan: se
listan en una advertencia al final de la importación.

## No se muestra la vista previa de las fotos

Active los avisos del mapa (**Ver → Mostrar avisos del mapa**) y compruebe que la foto sigue en la
subcarpeta `avnotes/` de la carpeta de destino: el campo `full_path` indica su ubicación esperada.

## Mensajes ocultos

**Complementos → OsmAnd bridge → Restablecer configuración guardada** vuelve a mostrar los mensajes que
ocultó.

## Compatibilidad

| | Linux | Windows | macOS |
|---|---|---|---|
| QGIS 3.22 – 3.x | ✅ | ✅ | ✅ (MacDroid) |
| QGIS 4.x | ✅ | ✅ | ✅ (MacDroid) |

Se admiten OsmAnd y OsmAnd+ en Android; iOS no.
