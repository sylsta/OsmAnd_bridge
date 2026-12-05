---
hide:
  - navigation
---

# OsmAnd bridge

![OsmAnd bridge 标志](assets/OsmAnd_logo.png){ align=right width=96 }

**OsmAnd bridge** 是一个 QGIS 插件，用于把在 Android 手机上使用 [OsmAnd](https://osmand.net/) 野外采集的数据导入
QGIS：轨迹（记录、规划或导入的）、收藏夹、行程（地图标记）以及音频、视频和照片笔记。

插件可以直接读取通过 USB 连接的手机中的数据，也可以读取复制到电脑上的 OsmAnd 文件夹。地理数据保存在一个
**GeoPackage** 文件中；音频、视频和照片笔记以原始格式复制，并放置在地图上。

[快速入门](quickstart.md){ .md-button .md-button--primary }
[安装](install.md){ .md-button }

## 导入的内容

| OsmAnd 数据 | 在 OsmAnd 文件夹中的位置 | QGIS 中的结果 |
|---|---|---|
| GPX 轨迹 | `tracks/rec/`（记录的）以及 `tracks/` 的其他文件夹（规划的路线、导入的轨迹……） | 轨迹、轨迹点、航点…… |
| 收藏夹 | `favorites/favorites.gpx`、`favorites/favorites-<分组>.gpx` | 每个收藏分组一个图层 |
| 行程（地图标记） | `itinerary.gpx` | 行程图层 |
| 音频、视频和照片笔记 | `avnotes/` | 音频、视频和照片点图层 |

详见 [导入的数据](usage/data.md)。

## 主要功能

- 在 Linux、Windows 和 macOS 上直接连接手机（MTP），或从本地文件夹导入。
- 自动在手机上查找 OsmAnd 数据文件夹，不受存储位置和 OsmAnd 版本（OsmAnd、OsmAnd+）的影响。
- 全部数据保存在一个 GeoPackage 中，图层按分组整理，地图自动缩放到导入的数据。
- 在地图提示中预览照片，为音频、视频和照片笔记提供"打开文件"操作。
- 支持 QGIS 3.22 及以上版本和 QGIS 4；界面语言包括中文、阿拉伯语、俄语、法语、葡萄牙语、西班牙语、希腊语、
  意大利语和英语。

!!! note "iPhone"
    仅支持 **Android** 上的 OsmAnd。如果您希望支持 iOS，欢迎借给作者一部 iPhone :)

## 链接

- 插件页面：[plugins.qgis.org](https://plugins.qgis.org/plugins/OsmAnd_bridge/)
- 源代码：[GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge)（镜像于
  [GitHub](https://github.com/sylsta/OsmAnd_bridge)）
- 问题报告和功能建议：[问题跟踪](https://github.com/sylsta/OsmAnd_bridge/issues)

## 如何引用

如果您在科研工作中使用本插件，请引用：

> Sylvain Théry, « OsmAnd Bridge »：一个 QGIS 3/4 插件，可从 Android 设备上的 OsmAnd 导入轨迹、收藏、行程和 AV
> 笔记。<https://doi.org/10.13140/RG.2.2.25138.16325>

## 致谢

- 作者：Sylvain Théry，CNRS，UMR 5281 ART-Dev。许可证：GNU GPL v3。
- 插件图标来自 OsmAnd，采用知识共享"署名-非商业性使用-禁止演绎"许可协议。
- 在 Windows 上，MTP 访问使用 [comtypes](https://pypi.org/project/comtypes/) 包，插件可以借助取自
  [eqip](https://github.com/automaps/eqip) 插件的代码为您自动安装。
- 在 macOS 上，通过 [MacDroid](https://www.macdroid.app/) 访问手机。
- AV 笔记的位置：OpenStreetMap 短链接，采用 [OSM shortlink](https://wiki.openstreetmap.org/wiki/Shortlink)
  算法。
