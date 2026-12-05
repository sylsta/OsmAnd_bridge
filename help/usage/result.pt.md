# Resultado no QGIS

## Ficheiros criados

```
<pasta de destino>/
├── AAAAMMDD-HHhMMmSSs_OsmAnd_bridge.gpkg   ← todas as camadas importadas
├── AAAAMMDD-HHhMMmSSs_OsmAnd_bridge.qgz    ← projeto QGIS, se ainda não tinha sido guardado
└── avnotes/                                ← cópia das notas de áudio, vídeo e fotografia
```

- Cada importação cria um novo **GeoPackage**, com a data e a hora da importação como nome.
- As camadas são acrescentadas ao projeto atual. Se o projeto já tinha sido guardado, é guardado de
  novo; caso contrário, é guardado na pasta de destino, com a data e a hora da importação como nome.
- Se o projeto estiver vazio, o seu sistema de referência de coordenadas passa a ser **WGS 84
  (EPSG:4326)**, o dos dados do OsmAnd. O SRC de um projeto que já tem camadas não é alterado: o QGIS
  reprojeta as camadas importadas em tempo real.

## Camadas e grupos

```
📁 Fundo do mapa
   └── OpenStreetMap
📁 Notas audiovisuais
   ├── Notas de áudio
   ├── Notas de vídeo
   └── Notas fotográficas
📁 Favoritos
   ├── favorites_waypoints
   └── favorites-Restaurants_waypoints
📁 Itinerário
📁 Trilhos
   ├── 2026-12-05_16-55_Sat_tracks
   └── …
📁 Pontos de trilho
📁 Pontos de passagem
```

- Só são criadas as camadas não vazias.
- Os grupos que já existem no projeto são reutilizados, mesmo que os tenha movido para dentro de outro
  grupo: uma segunda importação acrescenta as suas camadas aos mesmos grupos. Os nomes dos grupos seguem
  o idioma do QGIS.
- O mapa fica centrado nos dados importados.
- Os trilhos, os favoritos e os marcadores mantêm a cor escolhida no OsmAnd, e os trilhos a sua espessura
  (ver [Dados importados](data.md)).

## Notas de áudio, vídeo e fotografia

Cada camada de notas tem estes campos:

| Campo | Conteúdo |
|---|---|
| `full_path` | Caminho absoluto do ficheiro multimédia copiado |
| `relative_path` | Caminho relativo à pasta de destino (`./avnotes/…`) |
| `filename` | Nome do ficheiro |
| `type` | `audio`, `video` ou `picture` |
| `x`, `y` | Longitude e latitude (WGS 84) |
| `description` | Descrição acrescentada no OsmAnd, se existir |
| `date` | Data e hora da nota, se constarem do nome do ficheiro |

As camadas têm:

- **símbolos** para cada tipo (altifalante, câmara de vídeo, máquina fotográfica);
- uma ação **Abrir ficheiro** (tabela de atributos, mapa ou resultados da identificação) que abre o
  ficheiro com a aplicação predefinida do sistema;
- para as fotografias, uma **dica do mapa** que mostra a fotografia quando o rato passa sobre um ponto.
  Ative as dicas do mapa com **Ver → Mostrar dicas do mapa**.

## Fundo OpenStreetMap

Se houver ligação à Internet, é acrescentada uma camada de mosaicos OpenStreetMap ao grupo
**Fundo do mapa**, a não ser que o projeto já tenha uma. Sem ligação, é mostrado um aviso e a importação
continua.
