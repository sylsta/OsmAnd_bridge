#! python3  # noqa: E265

"""Make the GDAL GPX driver read the OsmAnd <extensions> of a whole GPX file.

The GDAL GPX driver reads the values of <extensions> sub-elements (osmand:speed,
osmand:color...) only if, when the file is opened, it finds an <extensions>
element in the first part of the file it scans, or an ``xmlns:ogr`` attribute on
the root <gpx> element. A track recorded by OsmAnd often has no extension on its
first points (no speed while standing still): GDAL then reads none of them. The
GPX_USE_EXTENSIONS configuration option does not help with recent GDAL versions:
it creates the fields, but leaves them empty.

The plugin therefore imports a copy of such a file, with ``xmlns:ogr`` added to
its root element. This module holds the part that needs no QGIS.
"""

import re
from typing import Optional

OGR_NAMESPACE_ATTRIBUTE = b' xmlns:ogr="http://osgeo.org/gdal"'

# opening tag of the root element: "<gpx" followed by a space, ">" or "/"
_ROOT_TAG = re.compile(rb"<gpx(?=[\s>/])")


def add_ogr_namespace(data: bytes) -> Optional[bytes]:
    """Return the GPX content with ``xmlns:ogr`` on its root element, or None if not needed.

    None is returned when the file has no <extensions> at all, when its root
    element already declares the ``ogr`` namespace, or when no <gpx> root is found.

    :param data: content of a GPX file
    :return: modified content, or None to read the original file
    """
    if b"<extensions" not in data:
        return None
    match = _ROOT_TAG.search(data)
    if match is None:
        return None
    tag_end = data.find(b">", match.end())
    if tag_end == -1 or b"xmlns:ogr" in data[match.end() : tag_end]:
        return None
    return data[: match.end()] + OGR_NAMESPACE_ATTRIBUTE + data[match.end() :]
