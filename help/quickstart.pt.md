# Primeiros passos

Este exemplo importa todos os dados de um telemóvel ligado por USB.

1. **Ligue o telemóvel**, desbloqueie-o e escolha **Transferência de ficheiros** na notificação USB.
2. No QGIS, clique no ícone **OsmAnd** da barra de ferramentas, ou em **Módulos → OsmAnd bridge →
   Importar trilhos, favoritos, itinerário e notas AV**.
3. Escolha **Dispositivo Android**. Leia o aviso sobre o acesso MTP e escolha o telemóvel na lista (o
   botão **↻** *Atualizar lista de dispositivos* atualiza a lista).
4. Clique no botão *Procurar ficheiros OsmAnd* junto à lista. O plugin procura a pasta do OsmAnd no
   telemóvel e copia os dados. Se encontrar várias pastas do OsmAnd, escolha uma na lista: a usada mais
   recentemente está pré-selecionada.
5. Na janela, os trilhos gravados estão selecionados (os outros trilhos de `tracks/` também são listados:
   selecione os que quiser) e as caixas **Favoritos**, **Itinerário** e **Notas audiovisuais** estão
   assinaladas quando esses dados existem. Desmarque o que não quiser.
6. **Escolha a pasta de destino** no computador e clique em **OK**.

No fim, as camadas estão organizadas em grupos no painel **Camadas**, o mapa fica centrado nos dados
importados e uma mensagem anuncia o fim da importação.

!!! tip "Sem ligar o telemóvel"
    Copie a pasta de dados do OsmAnd para o computador (a que contém `itinerary.gpx`, `tracks/`,
    `favorites/` e `avnotes/`), escolha **Diretório local** no passo 3 e selecione essa pasta.

A seguir: [como funciona a importação](usage/import.md) e [o que obtém no QGIS](usage/result.md).
