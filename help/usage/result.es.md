# Resultado en QGIS

## Archivos creados

```
<carpeta de destino>/
├── AAAAMMDD-HHhMMmSSs_OsmAnd_bridge.gpkg   ← todas las capas importadas
└── avnotes/                                ← copia de las notas de audio, vídeo y foto
```

- Cada importación crea un nuevo **GeoPackage**, nombrado según la fecha y la hora de la importación.
- Las capas se añaden al proyecto actual, que **no se guarda**: guárdelo cuando quiera. Si cierra el
  proyecto o abre otro durante la importación, la importación se cancela y no se añade nada al nuevo
  proyecto; los datos ya escritos permanecen en el GeoPackage.
- Si el proyecto está vacío, su sistema de referencia de coordenadas pasa a ser **WGS 84 (EPSG:4326)**,
  el de los datos de OsmAnd. El SRC de un proyecto que ya tiene capas no se modifica: QGIS reproyecta
  las capas importadas al vuelo.

## Capas y grupos

```
📁 Fondo de mapa
   └── OpenStreetMap
📁 Notas audiovisuales
   ├── Notas de audio
   ├── Notas de vídeo
   └── Notas de imagen
📁 Favoritos
   ├── favorites_waypoints
   └── favorites-Restaurants_waypoints
📁 Itinerario
📁 Trazas
   ├── 2026-12-05_16-55_Sat_tracks
   └── …
📁 Puntos de traza
📁 Puntos de paso
```

- Solo se crean las capas no vacías.
- Los grupos que ya existen en el proyecto se reutilizan, aunque los haya movido dentro de otro grupo:
  una segunda importación añade sus capas a los mismos grupos. Los nombres de los grupos siguen el
  idioma de QGIS.
- Si el proyecto no tenía capas, el mapa se acerca a los datos importados. Si no, el mensaje final
  ofrece un botón **Zoom a los datos importados**: el mapa no se mueve mientras trabaja.
- Las trazas, los favoritos y los marcadores conservan el color elegido en OsmAnd, y las trazas su grosor
  (véase [Datos importados](data.md)).

## Notas de audio, vídeo y foto

Cada capa de notas tiene estos campos:

| Campo | Contenido |
|---|---|
| `full_path` | Ruta absoluta del archivo multimedia copiado |
| `relative_path` | Ruta relativa a la carpeta de destino (`./avnotes/…`) |
| `filename` | Nombre del archivo |
| `type` | `audio`, `video` o `picture` |
| `x`, `y` | Longitud y latitud (WGS 84) |
| `description` | Descripción añadida en OsmAnd, si la hay |
| `date` | Fecha y hora de la nota, si figura en el nombre del archivo |

Las capas tienen:

- **símbolos** para cada tipo (altavoz, cámara de vídeo, cámara de fotos);
- una acción **Abrir archivo** (tabla de atributos, mapa o resultados de identificación) que abre el
  archivo con la aplicación predeterminada de su sistema;
- para las fotos, un **aviso del mapa** que muestra la foto cuando el ratón pasa sobre un punto. Active
  los avisos del mapa con **Ver → Mostrar avisos del mapa**.

La acción **Abrir archivo** y la información emergente de las fotos buscan el archivo junto al
GeoPackage (`relative_path`): siguen funcionando cuando la carpeta de destino se mueve o se copia a otro
ordenador, siempre que el GeoPackage y `avnotes/` permanezcan juntos.

## Fondo OpenStreetMap

Si hay conexión a Internet, se añade una capa de teselas OpenStreetMap al grupo **Fondo de mapa**, salvo
si el proyecto ya tiene una. Sin conexión, se muestra una advertencia y la importación continúa.
