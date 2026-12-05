# 安装

## 要求

| 软件 | 版本 |
|---|---|
| QGIS | 3.22 或更高版本（Qt5），或 QGIS 4（Qt6） |
| OsmAnd | Android 上的 OsmAnd 或 OsmAnd+ |
| 操作系统 | Linux、Windows 或 macOS |

## 安装插件

1. 在 QGIS 中打开 **插件 → 管理并安装插件…**。
2. 在 **全部** 选项卡中搜索 **OsmAnd bridge**。
3. 点击 **安装插件**。

插件会在工具栏添加一个 OsmAnd 图标，并在 **插件** 菜单中添加 **OsmAnd bridge** 菜单项。

## 连接手机

从复制到电脑上的文件夹导入时无需其他准备。若要直接从通过 USB 连接的手机读取数据（MTP 协议），请检查您的系统需要：

=== "Linux"

    插件使用桌面环境的 MTP 服务，并自动检测：

    - **KDE Plasma**：KIO（`kioclient5`），随 Plasma 一起安装；
    - **GNOME、Xfce、Cinnamon……**：gvfs（`gio`），需要 gvfs 的 MTP 后端（Debian 和 Ubuntu 上为 `gvfs-backends`
      软件包，Fedora 和 Arch 上为 `gvfs-mtp`）。

    通过 MTP 从手机复制速度较慢：数据较多时需要几分钟。

=== "Windows"

    插件通过 Python 包 **comtypes** 使用 Windows Portable Devices API。

    如果缺少 comtypes，插件会在打开导入窗口时提示安装。安装后请重启 QGIS。如果自动安装失败，请打开
    **OSGeo4W Shell** 并运行：

    ```
    pip install comtypes
    ```

=== "macOS"

    安装 [MacDroid](https://www.macdroid.app/)（免费版即可）。MacDroid 会把手机挂载为磁盘：插件直接读取文件，无需先复制。
    必要时插件会自动启动 MacDroid。

在手机上：

- 解锁屏幕；
- 在 USB 通知中选择 **文件传输**（MTP）；
- 如果开启了 USB 调试（ADB）且找不到手机，请关闭它。

## 更新与卸载

QGIS 插件管理器会提示更新。要移除插件，请在同一窗口中使用 **卸载插件**。插件设置保存在您的 QGIS 配置文件中；
使用 [重置已保存的设置](usage/settings.md) 可将其清除。
