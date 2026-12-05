#! python3  # noqa: E265

"""OsmAnd colours in QGIS styles (no QGIS needed).

OsmAnd stores the colour of a track, a favorite or a map marker in its GPX
extensions (osmand:color), imported as the "osmand_color" field. Android writes
it as "#AARRGGBB" (alpha first), sometimes as "#RRGGBB".
"""

import re

COLOR_FIELD = "osmand_color"

_HEX_COLOR = re.compile(r"^#[0-9A-Fa-f]{6}$")


def osmand_color_expression(default_color: str, field_name: str = COLOR_FIELD) -> str:
    """QGIS expression giving the "#RRGGBB" colour of a feature, or ``default_color``.

    The alpha of "#AARRGGBB" values is dropped: QGIS would read "#AARRGGBB" in another
    order on some versions, and OsmAnd colours are almost always opaque. Empty or
    unexpected values get the default colour of the layer style.

    :param default_color: "#RRGGBB" colour of the current style
    :param field_name: field holding the OsmAnd colour
    """
    if not _HEX_COLOR.match(default_color):
        raise ValueError(f"not a #RRGGBB colour: {default_color!r}")
    field = '"' + field_name.replace('"', '""') + '"'
    return (
        "CASE "
        f"WHEN regexp_match({field}, '^#[0-9A-Fa-f]{{8}}$') THEN '#' || right({field}, 6) "
        f"WHEN regexp_match({field}, '^#[0-9A-Fa-f]{{6}}$') THEN {field} "
        f"ELSE '{default_color}' "
        "END"
    )
