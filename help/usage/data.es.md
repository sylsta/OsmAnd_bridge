# Datos importados

## Trazas grabadas

La tabla lista los archivos GPX grabados por OsmAnd en `tracks/rec/`, incluidas sus subcarpetas
mensuales (`tracks/rec/2026-12/…`) creadas cuando OsmAnd está configurado para guardar las trazas por
mes. Para cada traza muestra el nombre del archivo (con su subcarpeta), su tamaño y su fecha de última
modificación. Todas las trazas están seleccionadas por defecto.

Cada archivo GPX puede contener varios tipos de objetos. Se crea una capa por cada tipo no vacío:

| Contenido GPX | Nombre de la capa | Grupo |
|---|---|---|
| Puntos de paso | `<archivo>_waypoints` | Puntos de paso |
| Rutas | `<archivo>_routes` | Rutas |
| Trazas | `<archivo>_tracks` | Trazas |
| Puntos de ruta | `<archivo>_route_points` | Puntos de ruta |
| Puntos de traza | `<archivo>_track_points` | Puntos de traza |

## Favoritos

La casilla **Favoritos** está disponible cuando la carpeta `favorites/` contiene archivos de favoritos.
Las versiones recientes de OsmAnd guardan un archivo por grupo de favoritos:

- `favorites.gpx`: favoritos sin grupo;
- `favorites-<grupo>.gpx`: un archivo por grupo, por ejemplo `favorites-Restaurants.gpx`;
- `favourites.gpx`: nombre antiguo, que también se lee.

Cada archivo se importa en sus propias capas (por ejemplo `favorites-Restaurants_waypoints`), todas en
el grupo **Favoritos**.

## Itinerario

`itinerary.gpx` contiene los **marcadores del mapa** de OsmAnd. Sus capas van al grupo **Itinerario**.
OsmAnd reescribe este archivo en cada inicio, por lo que a menudo está vacío: en ese caso no se crea
nada.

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
