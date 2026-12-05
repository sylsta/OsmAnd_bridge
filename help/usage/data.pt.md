# Dados importados

## Trilhos

A tabela lista todos os ficheiros GPX da pasta `tracks/` do OsmAnd e das suas subpastas: primeiro os trilhos
gravados pelo OsmAnd em `tracks/rec/` (incluindo as subpastas mensais como `tracks/rec/2026-12/…`, criadas
quando o OsmAnd guarda os trilhos por mês), depois os outros trilhos: rotas planeadas com o OsmAnd, trilhos
importados, as suas próprias pastas. Para cada trilho mostra o caminho dentro de `tracks/` (por exemplo
`rec/2026-12/2026-12-05_16-55_Sat.gpx` ou `Hiking/Pic_Saint-Loup.gpx`), o tamanho e a data da última
modificação. Os trilhos gravados estão selecionados por omissão; selecione os outros que quiser com
<kbd>Ctrl</kbd>+clique ou <kbd>Shift</kbd>+clique.

Os trilhos já importados no projeto atual aparecem a cinzento, com a dica *Já importado neste projeto*, e
não são selecionados por omissão: uma nova importação a partir do mesmo telemóvel só seleciona os trilhos
novos. Podem ser selecionados à mão.

Cada ficheiro GPX pode conter vários tipos de objetos. É criada uma camada por cada tipo não vazio:

| Conteúdo GPX | Nome da camada | Grupo |
|---|---|---|
| Pontos de passagem | `<ficheiro>_waypoints` | Pontos de passagem |
| Rotas | `<ficheiro>_routes` | Rotas |
| Trilhos | `<ficheiro>_tracks` | Trilhos |
| Pontos de rota | `<ficheiro>_route_points` | Pontos de rota |
| Pontos de trilho | `<ficheiro>_track_points` | Pontos de trilho |

Para um trilho gravado, as camadas têm o nome do ficheiro (`2026-12-05_16-55_Sat_tracks`). Para os outros
trilhos, o nome inclui também as suas pastas (`Hiking_Pic_Saint-Loup_tracks`), para que dois ficheiros com o
mesmo nome em pastas diferentes não se sobreponham; se um nome já estiver usado, é acrescentado `_2`, `_3`…

## Favoritos

A caixa **Favoritos** fica disponível quando a pasta `favorites/` contém ficheiros de favoritos. As
versões recentes do OsmAnd guardam um ficheiro por grupo de favoritos:

- `favorites.gpx`: favoritos sem grupo;
- `favorites-<grupo>.gpx`: um ficheiro por grupo, por exemplo `favorites-Restaurants.gpx`;
- `favourites.gpx`: nome antigo, ainda lido.

Cada ficheiro é importado para as suas próprias camadas (por exemplo
`favorites-Restaurants_waypoints`), todas no grupo **Favoritos**.

Se estes favoritos já estiverem no projeto atual com o mesmo conteúdo, a caixa não é assinalada (dica *Já
importado neste projeto*). Os favoritos alterados entretanto são importados de novo.

## Itinerário

`itinerary.gpx` contém os **marcadores do mapa** do OsmAnd. As suas camadas vão para o grupo
**Itinerário**. O OsmAnd reescreve este ficheiro em cada arranque, por isso está muitas vezes vazio:
nesse caso não é criado nada.

Se o mesmo itinerário já estiver no projeto atual, a caixa não é assinalada.

## Dados próprios do OsmAnd

O OsmAnd guarda os seus próprios dados nos ficheiros GPX: velocidade dos pontos de trilho, cor, ícone e
endereço dos favoritos, cor e espessura dos trilhos… Estes valores são mantidos em campos cujo nome começa
por `osmand_` (`osmand_speed`, `osmand_color`, `osmand_icon`, `osmand_address`…), mesmo quando só aparecem
muito adiante no ficheiro.

As cores e espessuras escolhidas no OsmAnd são usadas pelos símbolos: cor (`osmand_color`) dos trilhos,
dos favoritos e dos marcadores, espessura (`osmand_width`) dos trilhos. São lidas em cada trilho, ou para
todo o ficheiro GPX quando o OsmAnd as indica a esse nível. As espessuras são convertidas em milímetros:
fina 0,4, média 0,8, grossa 1,4, espessura personalizada 0,15 mm por píxel. Os elementos sem cor nem
espessura mantêm o estilo por omissão.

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

As notas audiovisuais já presentes no projeto atual não são importadas de novo: só as novas (a dica da
caixa indica quantas). Se não houver nenhuma nota nova, a caixa não é assinalada.
