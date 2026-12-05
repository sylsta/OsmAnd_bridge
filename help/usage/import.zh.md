# 导入数据

使用工具栏上的 **OsmAnd** 图标，或 **插件 → OsmAnd bridge → 导入轨迹、收藏夹、行程和视听笔记** 打开导入窗口。

当数据源有效、目标文件夹存在，并且至少选中一条轨迹或勾选一个复选框时，**OK** 按钮才可用。

## 从本地文件夹导入

选择 **本地目录**，然后选中复制到电脑上的 **OsmAnd 数据文件夹**：即包含 `itinerary.gpx`、`tracks/`、`favorites/` 和
`avnotes/` 的文件夹。在手机上它通常位于内部存储或 SD 卡的 `Android/media/net.osmand.plus/files`（免费版为
`net.osmand`）。

选中有效文件夹后，窗口会列出轨迹（已选中记录的轨迹），并勾选找到的数据对应的复选框。

## 从手机导入（MTP）

选择 **Android 设备**。第一次使用时，会有警告提醒 MTP 访问可能不稳定，在极少数情况下可能导致 QGIS 崩溃；勾选
**不再显示此消息** 即可隐藏。

1. 在列表中选择您的手机。连接手机后，**↻**（*刷新设备列表*）可刷新列表。
2. 点击 *搜索 OsmAnd 文件* 按钮。第二个警告会提醒复制可能需要几分钟。

### 如何找到 OsmAnd 文件夹

OsmAnd 的数据存放位置取决于 Android 版本、OsmAnd 版本以及其 *数据存储文件夹* 设置。因此，插件会在手机的每个存储空间
（内部存储、SD 卡）的应用文件夹中查找：

```
Android/data/net.osmand*/files
Android/media/net.osmand*/files
Android/obb/net.osmand*/files
```

可识别 OsmAnd 的所有变体（`net.osmand`、`net.osmand.plus`……）。只有包含 `itinerary.gpx` 的文件夹才会被保留：OsmAnd
每次启动时都会在当前数据文件夹中重写该文件，即使没有任何地图标记。

如果找到多个 OsmAnd 文件夹（例如在 OsmAnd 中更改了存储文件夹，或同时安装了 OsmAnd 和 OsmAnd+），会显示一个列表，
列出每个文件夹、其中的内容以及最后使用时间（其 `itinerary.gpx` 的日期）。默认选中最近使用的文件夹。选择要导入的文件夹，或取消。

### 复制

在 Linux 和 Windows 上，插件会把 `avnotes/`、`tracks/`、`favorites/` 和 `itinerary.gpx` 从手机复制到临时文件夹，
然后像本地文件夹一样填充窗口。在 macOS 上，直接读取由 MacDroid 挂载的手机。

!!! warning "请耐心等待"
    MTP 速度较慢，尤其是在 Linux 上以及照片或视频较多时：复制期间 QGIS 可能看起来没有响应。如果复制失败，请用文件管理器把
    OsmAnd 文件夹复制到电脑，然后使用 **本地目录**。

## 开始导入

选择要导入的轨迹（表格旁有 *全选* 和 *清除选择* 按钮；各列可以排序），勾选其他数据，选择目标文件夹，然后点击 **OK**。

如果某个文件无法导入，导入会继续处理其他文件。最后的消息会列出失败的文件；QGIS 日志（**视图 → 面板 → 日志消息**，
*OsmAnd bridge* 选项卡）会给出原因。

参见 [导入的数据](data.md) 了解从每个文件读取的内容，参见 [QGIS 中的结果](result.md) 了解创建的内容。
