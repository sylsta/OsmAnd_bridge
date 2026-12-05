# Instalação

## Requisitos

| Software | Versão |
|---|---|
| QGIS | 3.22 ou posterior (Qt5), ou QGIS 4 (Qt6) |
| OsmAnd | OsmAnd ou OsmAnd+ em Android |
| Sistema | Linux, Windows ou macOS |

## Instalar o plugin

1. No QGIS, abra **Módulos → Gerir e instalar módulos…**.
2. No separador **Todos**, procure **OsmAnd bridge**.
3. Clique em **Instalar módulo**.

O plugin acrescenta um ícone do OsmAnd à barra de ferramentas e uma entrada **OsmAnd bridge** ao menu
**Módulos**.

## Ligar o telemóvel

Importar a partir de uma pasta copiada no computador não exige mais nada. Para ler os dados
diretamente no telemóvel ligado por USB (protocolo MTP), verifique o que o seu sistema precisa:

=== "Linux"

    O plugin usa o serviço MTP do seu ambiente de trabalho, detetado automaticamente:

    - **KDE Plasma**: KIO (`kioclient5`), instalado com o Plasma;
    - **GNOME, Xfce, Cinnamon…**: gvfs (`gio`), com o módulo MTP do gvfs (pacote `gvfs-backends` em
      Debian e Ubuntu, `gvfs-mtp` em Fedora e Arch).

    A cópia a partir do telemóvel é lenta por MTP: conte com vários minutos para muitos dados.

=== "Windows"

    O plugin usa a API Windows Portable Devices através do pacote Python **comtypes**.

    Se o comtypes faltar, o plugin propõe instalá-lo ao abrir a janela de importação. Depois, reinicie
    o QGIS. Se a instalação automática falhar, abra a **OSGeo4W Shell** e execute:

    ```
    pip install comtypes
    ```

=== "macOS"

    Instale o [MacDroid](https://www.macdroid.app/) (a versão gratuita é suficiente). O MacDroid monta o
    telemóvel como um disco: o plugin lê então os ficheiros diretamente, sem os copiar. O plugin inicia
    o MacDroid se for preciso.

No telemóvel:

- desbloqueie o ecrã;
- na notificação USB, escolha **Transferência de ficheiros** (MTP);
- se a depuração USB (ADB) estiver ativa e o telemóvel não for encontrado, desative-a.

## Atualizações e desinstalação

As atualizações são propostas pelo gestor de módulos do QGIS. Para remover o plugin, use
**Desinstalar módulo** na mesma janela. As definições do plugin são conservadas no seu perfil do QGIS;
use [Repor definições guardadas](usage/settings.md) para as apagar.
