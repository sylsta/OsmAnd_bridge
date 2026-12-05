---
hide:
  - navigation
---

# OsmAnd bridge

![Логотип OsmAnd bridge](assets/OsmAnd_logo.png){ align=right width=96 }

**OsmAnd bridge** — модуль QGIS, который переносит в QGIS данные, собранные в поле с помощью
[OsmAnd](https://osmand.net/) на телефоне Android: записанные треки, избранное, маршрут (маркеры карты)
и аудио-, видео- и фотозаметки.

Модуль читает данные прямо с телефона, подключённого по USB, или из копии папки OsmAnd на компьютере.
Географические данные сохраняются в одном файле **GeoPackage**; аудио-, видео- и фотозаметки копируются
в исходном формате и размещаются на карте.

[Быстрый старт](quickstart.md){ .md-button .md-button--primary }
[Установка](install.md){ .md-button }

## Что импортируется

| Данные OsmAnd | Расположение в папке OsmAnd | Результат в QGIS |
|---|---|---|
| Записанные треки | `tracks/rec/*.gpx`, `tracks/rec/<гггг-мм>/*.gpx` | Треки, точки трека, путевые точки… |
| Избранное | `favorites/favorites.gpx`, `favorites/favorites-<группа>.gpx` | Один слой на группу избранного |
| Маршрут (маркеры карты) | `itinerary.gpx` | Слои маршрута |
| Аудио-, видео- и фотозаметки | `avnotes/` | Точечные слои аудио, видео и фото |

Подробности — в разделе [Импортируемые данные](usage/data.md).

## Основные возможности

- Прямое подключение к телефону (MTP) в Linux, Windows и macOS или импорт из локальной папки.
- Автоматический поиск папки данных OsmAnd на телефоне, независимо от хранилища и версии OsmAnd
  (OsmAnd, OsmAnd+).
- Всё в одном GeoPackage, слои разложены по группам, карта масштабируется на импортированные данные.
- Предпросмотр фотографий во всплывающих подсказках карты, действие «Открыть файл» для аудио-, видео- и
  фотозаметок.
- QGIS 3.22 и новее, а также QGIS 4; интерфейс на английском, арабском, греческом, испанском,
  итальянском, китайском, португальском, русском и французском.

!!! note "iPhone"
    Поддерживается только OsmAnd для **Android**. Если вам нужна поддержка iOS, одолжите автору iPhone :)

## Ссылки

- Страница модуля: [plugins.qgis.org](https://plugins.qgis.org/plugins/OsmAnd_bridge/)
- Исходный код: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge) (копия на
  [GitHub](https://github.com/sylsta/OsmAnd_bridge))
- Ошибки и предложения: [трекер задач](https://github.com/sylsta/OsmAnd_bridge/issues)

## Как цитировать

Если вы используете этот модуль в научной работе, пожалуйста, цитируйте:

> Sylvain Théry, « OsmAnd Bridge »: модуль QGIS 3/4, который импортирует треки, избранное, маршруты и
> AV-заметки из OsmAnd на устройствах Android. <https://doi.org/10.13140/RG.2.2.25138.16325>

## Благодарности

- Автор: Sylvain Théry, CNRS, UMR 5281 ART-Dev. Лицензия: GNU GPL v3.
- Значок модуля взят из OsmAnd и распространяется по лицензии Creative Commons «С указанием авторства —
  Некоммерческая — Без производных».
- В Windows доступ по MTP использует пакет [comtypes](https://pypi.org/project/comtypes/), который
  модуль может установить сам с помощью кода из модуля [eqip](https://github.com/automaps/eqip).
- В macOS доступ к телефону идёт через [MacDroid](https://www.macdroid.app/).
- Координаты AV-заметок: короткие ссылки OpenStreetMap, по алгоритму
  [OSM shortlink](https://wiki.openstreetmap.org/wiki/Shortlink).
