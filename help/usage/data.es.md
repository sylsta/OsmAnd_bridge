# Datos importados

## Trazas

La tabla lista todos los archivos GPX de la carpeta `tracks/` de OsmAnd y de sus subcarpetas: primero las
trazas grabadas por OsmAnd en `tracks/rec/` (incluidas las subcarpetas mensuales como
`tracks/rec/2026-12/…`, creadas cuando OsmAnd guarda las trazas por mes) y después las demás trazas: rutas
planificadas con OsmAnd, trazas importadas, sus propias carpetas. Para cada traza muestra su ruta dentro de
`tracks/` (por ejemplo `rec/2026-12/2026-12-05_16-55_Sat.gpx` o `Hiking/Pic_Saint-Loup.gpx`), su tamaño y su
fecha de última modificación. Las trazas grabadas están seleccionadas por defecto; seleccione las demás que
desee con <kbd>Ctrl</kbd>+clic o <kbd>Mayús</kbd>+clic.

Las trazas ya importadas en el proyecto actual aparecen en gris, con la información emergente *Ya
importada en este proyecto*, y no se seleccionan por defecto: una nueva importación desde el mismo
teléfono solo selecciona las trazas nuevas. Pueden seleccionarse a mano.

Cada archivo GPX puede contener varios tipos de objetos. Se crea una capa por cada tipo no vacío:

| Contenido GPX | Nombre de la capa | Grupo |
|---|---|---|
| Puntos de paso | `<archivo>_waypoints` | Puntos de paso |
| Rutas | `<archivo>_routes` | Rutas |
| Trazas | `<archivo>_tracks` | Trazas |
| Puntos de ruta | `<archivo>_route_points` | Puntos de ruta |
| Puntos de traza | `<archivo>_track_points` | Puntos de traza |

Para una traza grabada, las capas llevan el nombre del archivo (`2026-12-05_16-55_Sat_tracks`). Para las
demás trazas, el nombre incluye también sus carpetas (`Hiking_Pic_Saint-Loup_tracks`), para que dos archivos
con el mismo nombre en carpetas distintas no se sobrescriban; si un nombre ya está en uso, se añade `_2`,
`_3`…

## Favoritos

La casilla **Favoritos** está disponible cuando la carpeta `favorites/` contiene archivos de favoritos.
Las versiones recientes de OsmAnd guardan un archivo por grupo de favoritos:

- `favorites.gpx`: favoritos sin grupo;
- `favorites-<grupo>.gpx`: un archivo por grupo, por ejemplo `favorites-Restaurants.gpx`;
- `favourites.gpx`: nombre antiguo, que también se lee.

Cada archivo se importa en sus propias capas (por ejemplo `favorites-Restaurants_waypoints`), todas en
el grupo **Favoritos**.

Si estos favoritos ya están en el proyecto actual con el mismo contenido, la casilla no se marca
(información emergente *Ya importada en este proyecto*). Los favoritos modificados desde entonces se
vuelven a importar.

## Itinerario

`itinerary.gpx` contiene los **marcadores del mapa** de OsmAnd. Sus capas van al grupo **Itinerario**.
OsmAnd reescribe este archivo en cada inicio, por lo que a menudo está vacío: en ese caso no se crea
nada.

Si el mismo itinerario ya está en el proyecto actual, la casilla no se marca.

## Datos propios de OsmAnd

OsmAnd guarda sus propios datos en los archivos GPX: velocidad de los puntos de traza, color, icono y
dirección de los favoritos, color y grosor de las trazas… Estos valores se conservan en campos cuyo nombre
empieza por `osmand_` (`osmand_speed`, `osmand_color`, `osmand_icon`, `osmand_address`…), incluso cuando
solo aparecen muy adentro del archivo.

Los colores y grosores elegidos en OsmAnd se aplican a los símbolos: color (`osmand_color`) de las trazas,
los favoritos y los marcadores, grosor (`osmand_width`) de las trazas. Se leen en cada traza, o para todo
el archivo GPX cuando OsmAnd los indica a ese nivel. Los grosores se convierten a milímetros: fino 0,4,
medio 0,8, grueso 1,4, grosor personalizado 0,15 mm por píxel. Los elementos sin color ni grosor conservan
el estilo por defecto.

## Notas de audio, vídeo y foto

La casilla **Notas audiovisuales** está disponible cuando `avnotes/` contiene archivos multimedia. Se
importan los tipos de archivo que reconoce OsmAnd:

| Tipo | Extensiones | Capa |
|---|---|---|
| Audio | `3gp`, `3gpp`, `3ga`, `mp3`, `m4a`, `aac`, `wav`, `ogg`, `oga`, `opus`, `amr` | Notas de audio |
| Vídeo | `mp4`, `m4v`, `mov`, `avi`, `mkv`, `webm` | Notas de vídeo |
| Foto | `jpg`, `jpeg`, `png`, `gif`, `webp`, `bmp`, `heic`, `heif`, `svg`, `tif`, `tiff` | Notas de imagen |

### Ubicación de una nota

OsmAnd no guarda la ubicación dentro del archivo multimedia: la codifica en el **nombre del archivo**,
como un enlace corto de OpenStreetMap (8 caracteres seguidos de `--`, precisión de 1 a 2 m
aproximadamente). Se leen los dos formatos de nombre usados por OsmAnd:

| Formato | Ejemplo |
|---|---|
| Actual: `<Tipo>_<fecha>_<enlace corto>[_<n>].<ext>` | `Photo_2026-12-05_16-55-00_xVygQgkE--.jpg` |
| Antiguo: `<enlace corto>.<n>.<ext>` | `xVygQgkE--.1.jpg` |

También se reconoce una descripción añadida en OsmAnd delante del nombre, por ejemplo
`Mon rond-point xVygQgkE--.1.jpg`. Se guarda en el campo `description`; la fecha de la nota (solo en el
formato actual) en el campo `date`.

!!! note "Notas sin ubicación"
    Una nota tomada sin posición GPS no tiene enlace corto en su nombre (por ejemplo
    `Audio_2026-12-05_16-55-00.3gp`). No se puede situar en el mapa: no se importa y una advertencia
    lista esos archivos.

Los archivos multimedia se copian en la subcarpeta `avnotes/` de la carpeta de destino.

Las notas audiovisuales que ya están en el proyecto actual no se vuelven a importar: solo las nuevas (la
información emergente de la casilla indica cuántas). Si no hay ninguna nota nueva, la casilla no se marca.
