# Primeros pasos

Este ejemplo importa todos los datos de un teléfono conectado por USB.

1. **Conecte el teléfono**, desbloquéelo y elija **Transferencia de archivos** en la notificación USB.
2. En QGIS, haga clic en el icono **OsmAnd** de la barra de herramientas, o en **Complementos →
   OsmAnd bridge → Importar trazas, favoritos, itinerario y notas AV**.
3. Elija **Dispositivo Android**. Lea la advertencia sobre el acceso MTP y elija su teléfono en la
   lista (el botón **↻** *Actualizar lista de dispositivos* actualiza la lista).
4. Haga clic en el botón *Buscar archivos OsmAnd* junto a la lista. El complemento busca la carpeta de
   OsmAnd en el teléfono y copia los datos. Si encuentra varias carpetas de OsmAnd, elija una en la
   lista: la usada más recientemente está preseleccionada.
5. En la ventana, las trazas grabadas están seleccionadas (las demás trazas de `tracks/` también aparecen:
   seleccione las que desee) y las casillas **Favoritos**, **Itinerario** y **Notas audiovisuales** están
   marcadas cuando existen esos datos. Desmarque lo que no quiera.
6. **Elija la carpeta de destino** en su ordenador y haga clic en **Aceptar**.

Al final, las capas están ordenadas en grupos en el panel **Capas**, el mapa se centra en los datos
importados y un mensaje indica el final de la importación.

!!! tip "Sin conectar el teléfono"
    Copie la carpeta de datos de OsmAnd en su ordenador (la que contiene `itinerary.gpx`, `tracks/`,
    `favorites/` y `avnotes/`), elija **Directorio local** en el paso 3 y seleccione esa carpeta.

A continuación: [cómo funciona la importación](usage/import.md) y
[qué obtiene en QGIS](usage/result.md).
