# Resolução de problemas

## O botão OK continua desativado

Verifique se:

- a origem é válida: foi feita a procura num telemóvel, ou a pasta escolhida é a pasta de dados do
  OsmAnd;
- a pasta de destino existe;
- pelo menos um trilho está selecionado, ou uma das caixas **Favoritos**, **Itinerário**,
  **Notas audiovisuais** está assinalada.

## Nenhum telemóvel é encontrado

- Verifique o cabo USB, desbloqueie o telemóvel e escolha **Transferência de ficheiros** na notificação
  USB.
- Clique em **↻** para atualizar a lista. Desligar e voltar a ligar o telemóvel ajuda muitas vezes.
- Desative a depuração USB (ADB) no telemóvel.
- Linux: verifique se o serviço MTP do ambiente de trabalho está instalado (veja
  [Instalação](install.md)).
- Windows: verifique se o telemóvel aparece no Explorador de Ficheiros; o registo do QGIS (separador
  *OsmAnd bridge*) indica a causa de um erro de acesso.
- macOS: verifique se o MacDroid está instalado e vê o telemóvel.

## Os ficheiros do OsmAnd não são encontrados no telemóvel

O plugin só mantém as pastas que contêm `itinerary.gpx`; inicie o OsmAnd uma vez no telemóvel para que o
crie. Se o OsmAnd usar uma pasta de armazenamento personalizada, ou se a procura continuar a falhar,
copie a pasta de dados do OsmAnd para o computador e use **Diretório local**.

## São propostas várias pastas do OsmAnd

Acontece depois de mudar a pasta de armazenamento no OsmAnd, ou com o OsmAnd e o OsmAnd+ instalados. A
data mostrada é a última utilização da pasta pelo OsmAnd: a mais recente é normalmente a certa.

## O QGIS parece bloqueado durante a cópia

As cópias MTP são lentas, sobretudo com vídeos. Aguarde o fim. Se o QGIS fechar, copie a pasta do
OsmAnd com o gestor de ficheiros e use **Diretório local**.

## Um ficheiro não pôde ser importado

A importação continua com os outros ficheiros e lista as falhas no fim. A causa é escrita no registo do
QGIS: **Ver → Painéis → Mensagens de registo**, separador *OsmAnd bridge*. Junte-o ao seu
[relatório de erro](https://github.com/sylsta/OsmAnd_bridge/issues).

## Falta uma nota AV

As notas tiradas sem posição GPS não têm localização no nome do ficheiro e não são importadas: são
listadas num aviso no fim da importação.

## A pré-visualização das fotografias não aparece

Ative as dicas do mapa (**Ver → Mostrar dicas do mapa**) e verifique se a fotografia continua na
subpasta `avnotes/` da pasta de destino: o campo `full_path` indica a localização esperada.

## Mensagens escondidas

**Módulos → OsmAnd bridge → Repor definições guardadas** volta a mostrar as mensagens que escondeu.

## Compatibilidade

| | Linux | Windows | macOS |
|---|---|---|---|
| QGIS 3.22 – 3.x | ✅ | ✅ | ✅ (MacDroid) |
| QGIS 4.x | ✅ | ✅ | ✅ (MacDroid) |

São suportados o OsmAnd e o OsmAnd+ em Android; o iOS não.
