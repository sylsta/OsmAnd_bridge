#! python3  # noqa: E265

"""OsmAnd colours and track widths in QGIS styles (no QGIS needed).

OsmAnd stores the colour of a track, a favorite or a map marker in its GPX
extensions (osmand:color), imported as the "osmand_color" field. Android writes
it as "#AARRGGBB" (alpha first), sometimes as "#RRGGBB".

The width of a track (osmand:width) is "thin", "medium", "bold", or a number of
pixels from 1 to 24 (custom width). Colour and width can also be given for the
whole file, in the <extensions> of the <gpx> element: GDAL does not read those,
see read_gpx_appearance().
"""

import re
import xml.etree.ElementTree as ET
from typing import Dict, Optional

COLOR_FIELD = "osmand_color"
WIDTH_FIELD = "osmand_width"

#: line widths in millimetres (QGIS default line: 0.26 mm) of the OsmAnd presets
PRESET_WIDTHS_MM = {"thin": 0.4, "medium": 0.8, "bold": 1.4}
#: millimetres per pixel of an OsmAnd custom width (1 to 24 px: 0.15 to 3.6 mm)
MM_PER_CUSTOM_PIXEL = 0.15

_HEX_RGB = re.compile(r"^#[0-9A-Fa-f]{6}$")
_HEX_ARGB = re.compile(r"^#[0-9A-Fa-f]{8}$")
_CUSTOM_WIDTH = re.compile(r"^[0-9]{1,2}$")


def normalize_osmand_color(value: Optional[str]) -> Optional[str]:
    """Return "#rrggbb" for an OsmAnd colour ("#AARRGGBB" or "#RRGGBB"), or None."""
    value = (value or "").strip()
    if _HEX_ARGB.match(value):
        return "#" + value[3:].lower()
    if _HEX_RGB.match(value):
        return value.lower()
    return None


def osmand_width_mm(value: Optional[str]) -> Optional[float]:
    """Line width in millimetres of an OsmAnd width ("thin", "medium", "bold", "1" to "24"), or None."""
    value = (value or "").strip().lower()
    if value in PRESET_WIDTHS_MM:
        return PRESET_WIDTHS_MM[value]
    if _CUSTOM_WIDTH.match(value) and 1 <= int(value) <= 24:
        return round(int(value) * MM_PER_CUSTOM_PIXEL, 2)
    return None


def osmand_width_expression(default_width: float, field_name: str = WIDTH_FIELD) -> str:
    """QGIS expression giving the line width (mm) of a feature from its OsmAnd width, or ``default_width``."""
    default_width = float(default_width)
    field = '"' + field_name.replace('"', '""') + '"'
    presets = " ".join(f"WHEN lower({field}) = '{name}' THEN {mm}" for name, mm in PRESET_WIDTHS_MM.items())
    return (
        f"CASE {presets} "
        # nested CASE: to_int() only on digits; no BETWEEN (QGIS >= 3.26 only)
        f"WHEN regexp_match({field}, '^[0-9]{{1,2}}$') THEN "
        f"CASE WHEN to_int({field}) >= 1 AND to_int({field}) <= 24 "
        f"THEN to_int({field}) * {MM_PER_CUSTOM_PIXEL} ELSE {default_width} END "
        f"ELSE {default_width} "
        "END"
    )


def _local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def read_gpx_appearance(path: str) -> Dict[str, str]:
    """Read the OsmAnd colour and width given for a whole GPX file.

    They are the osmand:color and osmand:width children of the <extensions> of the
    root <gpx> element, which apply to every track of the file. The file is read as
    a stream (recorded tracks can be large).

    :param path: GPX file
    :return: {"color": ..., "width": ...} with the values found (raw text), maybe empty
    """
    appearance = {}
    depth = 0
    in_root_extensions = False
    try:
        for event, element in ET.iterparse(path, events=("start", "end")):
            if event == "start":
                depth += 1
                if depth == 2 and _local_name(element.tag) == "extensions":
                    in_root_extensions = True
                continue
            name = _local_name(element.tag)
            if in_root_extensions and depth == 3 and name in ("color", "width") and element.text:
                appearance[name] = element.text.strip()
            if depth == 2 and name == "extensions":
                in_root_extensions = False
            if depth > 2:
                element.clear()  # keep memory low on large tracks
            depth -= 1
    except (ET.ParseError, OSError):
        pass
    return appearance


def osmand_color_expression(default_color: str, field_name: str = COLOR_FIELD) -> str:
    """QGIS expression giving the "#RRGGBB" colour of a feature, or ``default_color``.

    The alpha of "#AARRGGBB" values is dropped: QGIS would read "#AARRGGBB" in another
    order on some versions, and OsmAnd colours are almost always opaque. Empty or
    unexpected values get the default colour of the layer style.

    :param default_color: "#RRGGBB" colour of the current style
    :param field_name: field holding the OsmAnd colour
    """
    if not _HEX_RGB.match(default_color):
        raise ValueError(f"not a #RRGGBB colour: {default_color!r}")
    field = '"' + field_name.replace('"', '""') + '"'
    return (
        "CASE "
        f"WHEN regexp_match({field}, '^#[0-9A-Fa-f]{{8}}$') THEN '#' || right({field}, 6) "
        f"WHEN regexp_match({field}, '^#[0-9A-Fa-f]{{6}}$') THEN {field} "
        f"ELSE '{default_color}' "
        "END"
    )
