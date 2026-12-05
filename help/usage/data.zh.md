# 导入的数据

## 轨迹

表格列出 OsmAnd `tracks/` 文件夹及其子文件夹中的所有 GPX 文件：先是 OsmAnd 记录在 `tracks/rec/` 中的轨迹（包括 OsmAnd 按月存储轨迹时创建的按月子文件夹，例如 `tracks/rec/2026-12/…`），然后是其他轨迹：用 OsmAnd 规划的路线、导入的轨迹以及您自己的文件夹。每条轨迹显示其在 `tracks/` 中的路径（例如 `rec/2026-12/2026-12-05_16-55_Sat.gpx` 或 `Hiking/Pic_Saint-Loup.gpx`）、大小和最后修改日期。默认选中记录的轨迹；其他需要的轨迹可用 <kbd>Ctrl</kbd>+单击或 <kbd>Shift</kbd>+单击选择。

一个 GPX 文件可以包含多种要素。每种非空要素都会创建一个图层：

| GPX 内容 | 图层名称 | 分组 |
|---|---|---|
| 航点 | `<文件>_waypoints` | 航点 |
| 路线 | `<文件>_routes` | 路线 |
| 轨迹 | `<文件>_tracks` | 轨迹 |
| 路线点 | `<文件>_route_points` | 路线点 |
| 轨迹点 | `<文件>_track_points` | 轨迹点 |

记录的轨迹，其图层以文件名命名（`2026-12-05_16-55_Sat_tracks`）。其他轨迹的图层名还包含其所在文件夹（`Hiking_Pic_Saint-Loup_tracks`），以免不同文件夹中的同名文件相互覆盖；如果名称已被使用，会加上 `_2`、`_3`……

## 收藏夹

当 `favorites/` 文件夹中有收藏文件时，**收藏夹** 复选框可用。较新版本的 OsmAnd 为每个收藏分组保存一个文件：

- `favorites.gpx`：没有分组的收藏；
- `favorites-<分组>.gpx`：每个分组一个文件，例如 `favorites-Restaurants.gpx`；
- `favourites.gpx`：旧文件名，仍可读取。

每个文件都会导入到各自的图层中（例如 `favorites-Restaurants_waypoints`），全部位于 **收藏** 分组。

## 行程

`itinerary.gpx` 包含 OsmAnd 的 **地图标记**。其图层放入 **行程** 分组。OsmAnd 每次启动都会重写此文件，因此它经常是空的：
这种情况下不会创建任何图层。

## OsmAnd 专有数据

OsmAnd 会在 GPX 文件中保存自己的数据：轨迹点的速度，收藏夹的颜色、图标和地址，轨迹的颜色和宽度……这些值保存在名称以 `osmand_` 开头的字段中（`osmand_speed`、`osmand_color`、`osmand_icon`、`osmand_address`……），即使它们只出现在文件较靠后的位置。

在 OsmAnd 中选择的颜色和宽度会用于符号：轨迹、收藏夹和地图标记的颜色（`osmand_color`），以及轨迹的宽度（`osmand_width`）。它们按每条轨迹读取；如果 OsmAnd 在整个 GPX 文件级别给出，则按文件读取。宽度换算为毫米：细 0.4，中 0.8，粗 1.4，自定义宽度每像素 0.15 毫米。没有颜色或宽度的要素保留默认样式。

## 音频、视频和照片笔记

当 `avnotes/` 中有媒体文件时，**视听笔记** 复选框可用。会导入 OsmAnd 识别的文件类型：

| 类型 | 扩展名 | 图层 |
|---|---|---|
| 音频 | `3gp`、`3gpp`、`3ga`、`mp3`、`m4a`、`aac`、`wav`、`ogg`、`oga`、`opus`、`amr` | 音频笔记 |
| 视频 | `mp4`、`m4v`、`mov`、`avi`、`mkv`、`webm` | 视频笔记 |
| 照片 | `jpg`、`jpeg`、`png`、`gif`、`webp`、`bmp`、`heic`、`heif`、`svg`、`tif`、`tiff` | 图片笔记 |

### 笔记的位置

OsmAnd 不会把位置保存在媒体文件内部，而是编码在 **文件名** 中，形式为 OpenStreetMap 短链接（8 个字符后跟 `--`，
精度约 1 至 2 米）。插件可读取 OsmAnd 使用的两种命名格式：

| 格式 | 示例 |
|---|---|
| 当前格式：`<类型>_<日期>_<短链接>[_<n>].<扩展名>` | `Photo_2026-12-05_16-55-00_xVygQgkE--.jpg` |
| 旧格式：`<短链接>.<n>.<扩展名>` | `xVygQgkE--.1.jpg` |

在 OsmAnd 中添加在文件名前面的描述也能识别，例如 `Mon rond-point xVygQgkE--.1.jpg`。描述保存在 `description` 字段；
笔记的日期（仅当前格式）保存在 `date` 字段。

!!! note "没有位置的笔记"
    没有 GPS 定位时拍摄的笔记，文件名中没有短链接（例如 `Audio_2026-12-05_16-55-00.3gp`）。它无法放置在地图上：
    不会被导入，并会有警告列出这些文件。

媒体文件会复制到目标文件夹的 `avnotes/` 子文件夹中。
