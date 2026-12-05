# Importar dados

Abra a janela de importação com o ícone **OsmAnd** da barra de ferramentas, ou com **Módulos → OsmAnd
bridge → Importar trilhos, favoritos, itinerário e notas AV**.

**OK** fica disponível quando a origem é válida, a pasta de destino existe e pelo menos um trilho está
selecionado ou uma caixa assinalada.

## A partir de uma pasta local

Escolha **Diretório local** e selecione a **pasta de dados do OsmAnd** copiada no computador: a que
contém `itinerary.gpx`, `tracks/`, `favorites/` e `avnotes/`. No telemóvel é normalmente
`Android/media/net.osmand.plus/files` (ou `net.osmand` para a versão gratuita), na memória interna ou no
cartão SD.

Logo que é escolhida uma pasta válida, a janela lista os trilhos (com os gravados selecionados) e assinala as caixas dos dados
encontrados.

## A partir do telemóvel (MTP)

Escolha **Dispositivo Android**. Da primeira vez, um aviso lembra que o acesso MTP pode ser instável e,
em casos raros, fazer o QGIS fechar; assinale **Não mostrar esta mensagem novamente** para o esconder.

1. Escolha o telemóvel na lista. **↻** (*Atualizar lista de dispositivos*) atualiza a lista depois de
   ligar o telemóvel.
2. Clique no botão *Procurar ficheiros OsmAnd*. Um segundo aviso lembra que a cópia pode demorar vários
   minutos.

### Como é encontrada a pasta do OsmAnd

O OsmAnd guarda os seus dados num local diferente consoante a versão do Android, a versão do OsmAnd e a
sua definição de *pasta de armazenamento de dados*. O plugin procura por isso, em cada armazenamento do
telemóvel (memória interna, cartão SD), nas pastas das aplicações:

```
Android/data/net.osmand*/files
Android/media/net.osmand*/files
Android/obb/net.osmand*/files
```

São reconhecidas todas as variantes do OsmAnd (`net.osmand`, `net.osmand.plus`…). Uma pasta só é
mantida se contiver `itinerary.gpx`: o OsmAnd reescreve este ficheiro na sua pasta de dados ativa em
cada arranque, mesmo sem nenhum marcador.

Se forem encontradas várias pastas do OsmAnd (por exemplo depois de mudar a pasta de armazenamento no
OsmAnd, ou com o OsmAnd e o OsmAnd+ instalados), uma lista mostra cada pasta, o que contém e a sua
última utilização (data do seu `itinerary.gpx`). A pasta usada mais recentemente está pré-selecionada.
Escolha a pasta a importar, ou cancele.

### Cópia

Em Linux e Windows, o plugin copia `favorites/` e `itinerary.gpx` do telemóvel para uma pasta temporária,
e limita-se a listar `tracks/` e `avnotes/`: a janela mostra os trilhos do telemóvel, e só os trilhos
selecionados e as notas audiovisuais localizadas são copiados, no momento da importação. Um trilho cuja
data o telemóvel não fornece é copiado de imediato para a ler. Em macOS, o telemóvel montado pelo MacDroid
é lido diretamente.

!!! warning "Paciência"
    O MTP é lento, sobretudo em Linux: a pesquisa no telemóvel demora, tal como a cópia de muitas
    fotografias ou vídeos durante a importação. Se a cópia falhar, copie a pasta do OsmAnd para o
    computador com o gestor de ficheiros e use **Diretório local**.

## Iniciar a importação

Selecione os trilhos a importar (botões *Selecionar tudo* e *Limpar seleção* junto à tabela; as colunas
podem ser ordenadas), assinale os outros dados, escolha a pasta de destino e clique em **OK**.

Sob a tabela, **Importar os pontos de trilho** pode ser desmarcada para importar só as linhas dos trilhos,
sem as camadas das posições gravadas (um ponto por posição GPS, com hora, altitude, velocidade…): o
GeoPackage e o projeto ficam mais leves. A escolha é mantida para as importações seguintes.

A importação decorre em segundo plano: o QGIS continua utilizável. Uma barra de progresso na barra de
mensagens, e a tarefa na barra de estado, mostram o seu avanço. **Cancelar** interrompe-a depois do
ficheiro em curso; as camadas já importadas são mantidas. Só corre uma importação de cada vez.

Se um ficheiro não puder ser importado, a importação continua com os outros. Uma mensagem final lista os
ficheiros que falharam; o registo do QGIS (**Ver → Painéis → Mensagens de registo**, separador
*OsmAnd bridge*) indica a causa.

Veja [Dados importados](data.md) para o que é lido em cada ficheiro e
[Resultado no QGIS](result.md) para o que é criado.
