---
hide:
  - navigation
---

# OsmAnd bridge

![شعار OsmAnd bridge](assets/OsmAnd_logo.png){ align=left width=96 }

**OsmAnd bridge** إضافة لبرنامج QGIS تنقل إلى QGIS البيانات التي جمعتها في الميدان باستخدام
[OsmAnd](https://osmand.net/) على هاتف Android: المضمارات (المسجلة أو المخطط لها أو المستوردة)، والمفضلة، وخط السير (علامات الخريطة)،
والملاحظات الصوتية والمرئية والمصورة.

تقرأ الإضافة البيانات مباشرة من الهاتف الموصول عبر USB، أو من نسخة من مجلد OsmAnd على حاسوبك. تُحفظ البيانات
الجغرافية في ملف **GeoPackage** واحد؛ وتُنسخ الملاحظات الصوتية والمرئية والمصورة بصيغتها الأصلية وتوضع على
الخريطة.

[البدء السريع](quickstart.md){ .md-button .md-button--primary }
[التثبيت](install.md){ .md-button }

## ما الذي يُستورد

| بيانات OsmAnd | الموقع في مجلد OsmAnd | النتيجة في QGIS |
|---|---|---|
| مضمارات GPX | `tracks/rec/` (المسجلة) والمجلدات الأخرى في `tracks/` (المسارات المخطط لها، المضمارات المستوردة…) | مضمارات، نقاط المضمار، نقاط الطريق… |
| المفضلة | `favorites/favorites.gpx`، `favorites/favorites-<مجموعة>.gpx` | طبقة لكل مجموعة من المفضلة |
| خط السير (علامات الخريطة) | `itinerary.gpx` | طبقات خط السير |
| الملاحظات الصوتية والمرئية والمصورة | `avnotes/` | طبقات نقطية للصوت والفيديو والصور |

التفاصيل في صفحة [البيانات المستوردة](usage/data.md).

## الميزات الرئيسية

- اتصال مباشر بالهاتف (MTP) على Linux وWindows وmacOS، أو استيراد من مجلد محلي.
- بحث تلقائي عن مجلد بيانات OsmAnd على الهاتف، أيًّا كانت وحدة التخزين ونسخة OsmAnd (OsmAnd وOsmAnd+).
- كل البيانات في GeoPackage واحد، والطبقات مرتبة في مجموعات، والخريطة مكبّرة على البيانات المستوردة.
- معاينة الصور في تلميحات الخريطة، وإجراء «فتح ملف» للملاحظات الصوتية والمرئية والمصورة.
- QGIS 3.22 وما بعده، وQGIS 4؛ الواجهة بالعربية والإنجليزية والإسبانية والإيطالية والبرتغالية والروسية
  والصينية والفرنسية واليونانية.

!!! note "iPhone"
    لا يُدعم إلا OsmAnd على **Android**. إن أردت دعم iOS، فلا تتردد في إعارة المؤلف جهاز iPhone :)

## روابط

- صفحة الإضافة: [plugins.qgis.org](https://plugins.qgis.org/plugins/OsmAnd_bridge/)
- الشيفرة المصدرية: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge) (نسخة على
  [GitHub](https://github.com/sylsta/OsmAnd_bridge))
- الأخطاء والاقتراحات: [متتبع المشكلات](https://github.com/sylsta/OsmAnd_bridge/issues)

## كيفية الاستشهاد

إذا استخدمت هذه الإضافة في عمل علمي، يرجى الاستشهاد بما يلي:

> Sylvain Théry, « OsmAnd Bridge »: إضافة لـ QGIS 3/4 تستورد المضمارات والمفضلة وخطوط السير والملاحظات
> السمعية البصرية من OsmAnd على أجهزة Android. <https://doi.org/10.13140/RG.2.2.25138.16325>

## شكر وتقدير

- المؤلف: Sylvain Théry، المركز الوطني للبحث العلمي CNRS، UMR 5281 ART-Dev. الترخيص: GNU GPL v3.
- أيقونة الإضافة مأخوذة من OsmAnd ومرخصة بموجب المشاع الإبداعي: نسب المصنف - غير تجاري - منع الاشتقاق.
- على Windows، يستخدم الوصول عبر MTP حزمة [comtypes](https://pypi.org/project/comtypes/)، التي يمكن للإضافة
  تثبيتها لك بشيفرة مأخوذة من إضافة [eqip](https://github.com/automaps/eqip).
- على macOS، يتم الوصول إلى الهاتف عبر [MacDroid](https://www.macdroid.app/).
- مواقع الملاحظات السمعية البصرية: روابط OpenStreetMap المختصرة، وفق خوارزمية
  [OSM shortlink](https://wiki.openstreetmap.org/wiki/Shortlink).
