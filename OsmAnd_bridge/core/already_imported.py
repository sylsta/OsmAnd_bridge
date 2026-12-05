#! python3  # noqa: E265

"""What the current project already holds from an earlier import (no QGIS needed).

The layers created by an import keep, as custom properties saved in the project,
the file they come from (tracks.SOURCE_PROPERTY) and, for favorites and the
itinerary, the SHA-1 of its content (SOURCE_SHA1_PROPERTY): these files change
over time (new favorites, itinerary rewritten at every start of OsmAnd), so they
are "already imported" only when their content is the same. A date would not do:
files copied from a phone get the date of the copy.

AV notes never change once taken: they are compared by file name, and only the
new ones are imported.

Layers made by former versions have no such property: they are recognised by
their GeoPackage layer names (e.g. "favorites_waypoints", "audio").
"""

import hashlib
from dataclasses import dataclass, field
from pathlib import PurePosixPath
from typing import Dict, FrozenSet, Iterable, Optional, Set

from .tracks import GPX_LAYER_SUFFIXES

#: SHA-1 of the content of the file a layer comes from (favorites, itinerary)
SOURCE_SHA1_PROPERTY = "osmand_bridge/source_sha1"

#: source of the AV note layers, and their GeoPackage layer names
AVNOTES_SOURCE = "avnotes"
AVNOTES_LAYERS = ("audio", "video", "picture")


@dataclass
class ProjectLayer:
    """What matters here of a layer of the project."""

    #: tracks.SOURCE_PROPERTY of the layer, e.g. "favorites/favorites.gpx", None if not set
    source: Optional[str] = None
    #: SOURCE_SHA1_PROPERTY of the layer, None if not set
    sha1: Optional[str] = None
    #: GeoPackage layer name ("...|layername=<name>"), None for another kind of layer
    gpkg_layer: Optional[str] = None
    #: values of the "filename" field, for AV note layers
    note_names: FrozenSet[str] = field(default_factory=frozenset)

    @property
    def is_avnotes(self) -> bool:
        if self.source is not None:
            return self.source == AVNOTES_SOURCE
        return (self.gpkg_layer or "").lower() in AVNOTES_LAYERS


def file_sha1(path: str) -> Optional[str]:
    """SHA-1 of a file content, None if it cannot be read."""
    digest = hashlib.sha1()
    try:
        with open(path, "rb") as file:
            for block in iter(lambda: file.read(1 << 16), b""):
                digest.update(block)
    except OSError:
        return None
    return digest.hexdigest()


def unchanged_files(files: Dict[str, Optional[str]], layers: Iterable[ProjectLayer]) -> Set[str]:
    """Return the files already imported into the project with the same content.

    :param files: {path relative to the OsmAnd folder: SHA-1 of its content}, e.g.
        {"favorites/favorites.gpx": "3f2a..."}
    :param layers: layers of the project
    :return: the paths of ``files`` already imported and unchanged since. A layer of a
        former version (no source property) counts when its GeoPackage name is the one
        the plugin gives to the file ("<file name without .gpx>_<GPX layer>").
    """
    layers = list(layers)
    found = set()
    for path, sha1 in files.items():
        stem = PurePosixPath(path).stem.lower()
        legacy_names = {f"{stem}_{suffix}" for suffix in GPX_LAYER_SUFFIXES}
        for layer in layers:
            if layer.source is not None:
                if layer.source == path and sha1 is not None and layer.sha1 == sha1:
                    found.add(path)
                    break
            elif (layer.gpkg_layer or "").lower() in legacy_names:
                found.add(path)
                break
    return found


def imported_note_names(layers: Iterable[ProjectLayer]) -> Set[str]:
    """Return the names of the AV note files already in the project."""
    names = set()
    for layer in layers:
        if layer.is_avnotes:
            names.update(layer.note_names)
    return names
