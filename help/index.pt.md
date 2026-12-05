---
hide:
  - navigation
---

# OsmAnd bridge

![Logótipo do OsmAnd bridge](assets/OsmAnd_logo.png){ align=right width=96 }

O **OsmAnd bridge** é um plugin do QGIS que traz para o QGIS os dados recolhidos no terreno com o
[OsmAnd](https://osmand.net/) num telemóvel Android: trilhos (gravados, planeados ou importados), favoritos, itinerário
(marcadores do mapa) e notas de áudio, vídeo e fotografia.

O plugin lê os dados diretamente no telemóvel ligado por USB, ou numa cópia da pasta do OsmAnd no seu
computador. Os dados geográficos são guardados num único ficheiro **GeoPackage**; as notas de áudio,
vídeo e fotografia são copiadas no formato original e colocadas no mapa.

[Primeiros passos](quickstart.md){ .md-button .md-button--primary }
[Instalação](install.md){ .md-button }

## O que é importado

| Dados do OsmAnd | Localização na pasta do OsmAnd | Resultado no QGIS |
|---|---|---|
| Trilhos GPX | `tracks/rec/` (gravados) e as outras pastas de `tracks/` (rotas planeadas, trilhos importados…) | Trilhos, pontos de trilho, pontos de passagem… |
| Favoritos | `favorites/favorites.gpx`, `favorites/favorites-<grupo>.gpx` | Uma camada por grupo de favoritos |
| Itinerário (marcadores do mapa) | `itinerary.gpx` | Camadas de itinerário |
| Notas de áudio, vídeo e fotografia | `avnotes/` | Camadas de pontos de áudio, vídeo e fotografia |

Os pormenores estão em [Dados importados](usage/data.md).

## Funcionalidades principais

- Ligação direta ao telemóvel (MTP) em Linux, Windows e macOS, ou importação a partir de uma pasta
  local.
- Procura automática da pasta de dados do OsmAnd no telemóvel, qualquer que seja o armazenamento e a
  versão do OsmAnd (OsmAnd, OsmAnd+).
- Tudo num único GeoPackage, camadas organizadas em grupos, mapa centrado nos dados importados.
- Pré-visualização das fotografias nas dicas do mapa, ação «Abrir ficheiro» para as notas de áudio,
  vídeo e fotografia.
- QGIS 3.22 e posteriores, e QGIS 4; interface em árabe, chinês, espanhol, francês, grego, inglês,
  italiano, português e russo.

!!! note "iPhone"
    Só é suportado o OsmAnd em **Android**. Se quiser suporte para iOS, não hesite em emprestar um
    iPhone ao autor :)

## Ligações

- Página do plugin: [plugins.qgis.org](https://plugins.qgis.org/plugins/OsmAnd_bridge/)
- Código-fonte: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge) (cópia no
  [GitHub](https://github.com/sylsta/OsmAnd_bridge))
- Erros e sugestões: [gestor de problemas](https://github.com/sylsta/OsmAnd_bridge/issues)

## Como citar

Se usar este plugin num trabalho científico, cite:

> Sylvain Théry, « OsmAnd Bridge »: um plugin do QGIS 3/4 que importa trilhos, favoritos, itinerários
> e notas AV do OsmAnd em dispositivos Android. <https://doi.org/10.13140/RG.2.2.25138.16325>

## Créditos

- Autor: Sylvain Théry, CNRS, UMR 5281 ART-Dev. Licença: GNU GPL v3.
- O ícone do plugin vem do OsmAnd e está sob a licença Creative Commons
  Atribuição-NãoComercial-SemDerivações.
- Em Windows, o acesso MTP usa o pacote [comtypes](https://pypi.org/project/comtypes/), que o plugin
  pode instalar por si com código retirado do plugin [eqip](https://github.com/automaps/eqip).
- Em macOS, o acesso ao telemóvel passa pelo [MacDroid](https://www.macdroid.app/).
- Localização das notas AV: ligações curtas do OpenStreetMap, segundo o algoritmo
  [OSM shortlink](https://wiki.openstreetmap.org/wiki/Shortlink).
