# Instalación

## Requisitos

| Software | Versión |
|---|---|
| QGIS | 3.22 o posterior (Qt5), o QGIS 4 (Qt6) |
| OsmAnd | OsmAnd u OsmAnd+ en Android |
| Sistema | Linux, Windows o macOS |

## Instalar el complemento

1. En QGIS, abra **Complementos → Administrar e instalar complementos…**.
2. En la pestaña **Todos**, busque **OsmAnd bridge**.
3. Haga clic en **Instalar complemento**.

El complemento añade un icono de OsmAnd a la barra de herramientas y una entrada **OsmAnd bridge** al
menú **Complementos**.

## Conectar el teléfono

Importar desde una carpeta copiada en su ordenador no requiere nada más. Para leer los datos
directamente en el teléfono conectado por USB (protocolo MTP), compruebe lo que necesita su sistema:

=== "Linux"

    El complemento usa el servicio MTP de su entorno de escritorio, detectado automáticamente:

    - **KDE Plasma**: KIO (`kioclient5`), instalado con Plasma;
    - **GNOME, Xfce, Cinnamon…**: gvfs (`gio`), con el módulo MTP de gvfs (paquete `gvfs-backends`
      en Debian y Ubuntu, `gvfs-mtp` en Fedora y Arch).

    La copia desde el teléfono es lenta por MTP: cuente varios minutos para muchos datos.

=== "Windows"

    El complemento usa la API Windows Portable Devices a través del paquete de Python **comtypes**.

    Si falta comtypes, el complemento propone instalarlo al abrir la ventana de importación. Después,
    reinicie QGIS. Si la instalación automática falla, abra **OSGeo4W Shell** y ejecute:

    ```
    pip install comtypes
    ```

=== "macOS"

    Instale [MacDroid](https://www.macdroid.app/) (la versión gratuita basta). MacDroid monta el
    teléfono como un disco: el complemento lee entonces los archivos directamente, sin copiarlos.
    El complemento inicia MacDroid si es necesario.

En el teléfono:

- desbloquee la pantalla;
- en la notificación USB, elija **Transferencia de archivos** (MTP);
- si la depuración USB (ADB) está activada y no se encuentra el teléfono, desactívela.

## Actualizaciones y desinstalación

El administrador de complementos de QGIS propone las actualizaciones. Para quitar el complemento, use
**Desinstalar complemento** en la misma ventana. La configuración del complemento se conserva en su
perfil de QGIS; use [Restablecer configuración guardada](usage/settings.md) para borrarla.
