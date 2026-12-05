---
hide:
  - navigation
---

# OsmAnd bridge

![Logo de OsmAnd bridge](assets/OsmAnd_logo.png){ align=right width=96 }

**OsmAnd bridge** es un complemento de QGIS que lleva a QGIS los datos recogidos en el terreno con
[OsmAnd](https://osmand.net/) en un teléfono Android: trazas (grabadas, planificadas o importadas), favoritos, itinerario
(marcadores del mapa) y notas de audio, vídeo y foto.

El complemento lee los datos directamente en el teléfono conectado por USB, o en una copia de la
carpeta de OsmAnd en su ordenador. Los datos geográficos se guardan en un único archivo **GeoPackage**;
las notas de audio, vídeo y foto se copian en su formato original y se sitúan en el mapa.

[Primeros pasos](quickstart.md){ .md-button .md-button--primary }
[Instalación](install.md){ .md-button }

## Qué se importa

| Datos de OsmAnd | Ubicación en la carpeta de OsmAnd | Resultado en QGIS |
|---|---|---|
| Trazas GPX | `tracks/rec/` (grabadas) y las demás carpetas de `tracks/` (rutas planificadas, trazas importadas…) | Trazas, puntos de traza, puntos de paso… |
| Favoritos | `favorites/favorites.gpx`, `favorites/favorites-<grupo>.gpx` | Una capa por grupo de favoritos |
| Itinerario (marcadores del mapa) | `itinerary.gpx` | Capas de itinerario |
| Notas de audio, vídeo y foto | `avnotes/` | Capas de puntos de audio, vídeo y foto |

Los detalles están en [Datos importados](usage/data.md).

## Funciones principales

- Conexión directa al teléfono (MTP) en Linux, Windows y macOS, o importación desde una carpeta local.
- Búsqueda automática de la carpeta de datos de OsmAnd en el teléfono, sea cual sea el almacenamiento y
  la versión de OsmAnd (OsmAnd, OsmAnd+).
- Todo en un único GeoPackage, capas ordenadas en grupos, mapa centrado en los datos importados.
- Vista previa de las fotos en los avisos del mapa, acción «Abrir archivo» para las notas de audio,
  vídeo y foto.
- QGIS 3.22 y posteriores, y QGIS 4; interfaz en árabe, chino, español, francés, griego, inglés,
  italiano, portugués y ruso.

!!! note "iPhone"
    Solo se admite OsmAnd en **Android**. Si quiere soporte para iOS, no dude en prestarle un iPhone al
    autor :)

## Enlaces

- Página del complemento: [plugins.qgis.org](https://plugins.qgis.org/plugins/OsmAnd_bridge/)
- Código fuente: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge) (copia en
  [GitHub](https://github.com/sylsta/OsmAnd_bridge))
- Errores y propuestas: [gestor de incidencias](https://github.com/sylsta/OsmAnd_bridge/issues)

## Cómo citar

Si utiliza este complemento en un trabajo científico, cite:

> Sylvain Théry, « OsmAnd Bridge »: un complemento de QGIS 3/4 que importa trazas, favoritos,
> itinerarios y notas AV desde OsmAnd en dispositivos Android. <https://doi.org/10.13140/RG.2.2.25138.16325>

## Créditos

- Autor: Sylvain Théry, CNRS, UMR 5281 ART-Dev. Licencia: GNU GPL v3.
- El icono del complemento procede de OsmAnd y tiene licencia Creative Commons
  Atribución-NoComercial-SinDerivadas.
- En Windows, el acceso MTP usa el paquete [comtypes](https://pypi.org/project/comtypes/), que el
  complemento puede instalar por usted con código tomado del complemento
  [eqip](https://github.com/automaps/eqip).
- En macOS, el acceso al teléfono pasa por [MacDroid](https://www.macdroid.app/).
- Ubicación de las notas AV: enlaces cortos de OpenStreetMap, según el algoritmo
  [OSM shortlink](https://wiki.openstreetmap.org/wiki/Shortlink).
