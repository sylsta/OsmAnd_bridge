# Dados importados

## Trilhos gravados

A tabela lista os ficheiros GPX gravados pelo OsmAnd em `tracks/rec/`, incluindo as subpastas mensais
(`tracks/rec/2026-12/…`) criadas quando o OsmAnd está configurado para guardar os trilhos por mês. Para
cada trilho mostra o nome do ficheiro (com a sua subpasta), o tamanho e a data da última modificação.
Todos os trilhos estão selecionados por omissão.

Cada ficheiro GPX pode conter vários tipos de objetos. É criada uma camada por cada tipo não vazio:

| Conteúdo GPX | Nome da camada | Grupo |
|---|---|---|
| Pontos de passagem | `<ficheiro>_waypoints` | Pontos de passagem |
| Rotas | `<ficheiro>_routes` | Rotas |
| Trilhos | `<ficheiro>_tracks` | Trilhos |
| Pontos de rota | `<ficheiro>_route_points` | Pontos de rota |
| Pontos de trilho | `<ficheiro>_track_points` | Pontos de trilho |

## Favoritos

A caixa **Favoritos** fica disponível quando a pasta `favorites/` contém ficheiros de favoritos. As
versões recentes do OsmAnd guardam um ficheiro por grupo de favoritos:

- `favorites.gpx`: favoritos sem grupo;
- `favorites-<grupo>.gpx`: um ficheiro por grupo, por exemplo `favorites-Restaurants.gpx`;
- `favourites.gpx`: nome antigo, ainda lido.

Cada ficheiro é importado para as suas próprias camadas (por exemplo
`favorites-Restaurants_waypoints`), todas no grupo **Favoritos**.

## Itinerário

`itinerary.gpx` contém os **marcadores do mapa** do OsmAnd. As suas camadas vão para o grupo
**Itinerário**. O OsmAnd reescreve este ficheiro em cada arranque, por isso está muitas vezes vazio:
nesse caso não é criado nada.

## Notas de áudio, vídeo e fotografia

A caixa **Notas audiovisuais** fica disponível quando `avnotes/` contém ficheiros multimédia. São
importados os tipos de ficheiro reconhecidos pelo OsmAnd:

| Tipo | Extensões | Camada |
|---|---|---|
| Áudio | `3gp`, `3gpp`, `3ga`, `mp3`, `m4a`, `aac`, `wav`, `ogg`, `oga`, `opus`, `amr` | Notas de áudio |
| Vídeo | `mp4`, `m4v`, `mov`, `avi`, `mkv`, `webm` | Notas de vídeo |
| Fotografia | `jpg`, `jpeg`, `png`, `gif`, `webp`, `bmp`, `heic`, `heif`, `svg`, `tif`, `tiff` | Notas fotográficas |

### Localização de uma nota

O OsmAnd não guarda a localização dentro do ficheiro multimédia: codifica-a no **nome do ficheiro**,
como uma ligação curta do OpenStreetMap (8 caracteres seguidos de `--`, precisão de cerca de 1 a 2 m).
São lidos os dois formatos de nome usados pelo OsmAnd:

| Formato | Exemplo |
|---|---|
| Atual: `<Tipo>_<data>_<ligação curta>[_<n>].<ext>` | `Photo_2026-12-05_16-55-00_xVygQgkE--.jpg` |
| Antigo: `<ligação curta>.<n>.<ext>` | `xVygQgkE--.1.jpg` |

Também é reconhecida uma descrição acrescentada no OsmAnd antes do nome, por exemplo
`Mon rond-point xVygQgkE--.1.jpg`. É guardada no campo `description`; a data da nota (só no formato
atual) no campo `date`.

!!! note "Notas sem localização"
    Uma nota tirada sem posição GPS não tem ligação curta no nome (por exemplo
    `Audio_2026-12-05_16-55-00.3gp`). Não pode ser colocada no mapa: não é importada e um aviso lista
    esses ficheiros.

Os ficheiros multimédia são copiados para a subpasta `avnotes/` da pasta de destino.
