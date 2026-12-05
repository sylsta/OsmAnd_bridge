#! python3  # noqa: E265

"""Find the tracks of an OsmAnd data folder.

OsmAnd keeps GPX tracks in its ``tracks/`` folder:

- ``tracks/rec/``: tracks recorded by OsmAnd, possibly in monthly sub-folders
  such as ``tracks/rec/2026-12/`` when the "track storage directory" setting is
  not the default (SavingTrackHelper);
- other sub-folders and ``tracks/`` itself: routes planned in OsmAnd, imported
  tracks, tracks sorted into the user's own folders.

Pure Python: no QGIS import here, so that it can be unit tested.
"""

# standard
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path, PurePosixPath
from typing import Iterable, List, Union

TRACKS_DIR = "tracks"
RECORDED_SUBDIR = "rec"


def is_recorded_track(relative_path: str) -> bool:
    """Tell whether a track path, relative to tracks/, is a recorded track (tracks/rec/...)."""
    return PurePosixPath(relative_path).parts[:1] == (RECORDED_SUBDIR,)


def track_layer_prefix(relative_path: str) -> str:
    """Prefix of the GeoPackage layers of a track, from its path relative to tracks/.

    - recorded tracks keep the file name only, as in earlier versions of the plugin
      ("rec/2026-12/2026-12-05_16-55_Sat.gpx" -> "2026-12-05_16-55_Sat");
    - other tracks get their folders too, to tell apart files with the same name
      in different folders ("Hiking/Pic Saint-Loup.gpx" -> "Hiking_Pic Saint-Loup").
    """
    path = PurePosixPath(relative_path)
    if is_recorded_track(relative_path):
        return path.stem
    return "_".join([*path.parent.parts, path.stem]) if path.parent.parts else path.stem


def unique_name(name: str, used: set) -> str:
    """Return ``name``, or ``name_2``, ``name_3``... if already used; the result is added to ``used``."""
    candidate, index = name, 1
    while candidate.lower() in used:
        index += 1
        candidate = f"{name}_{index}"
    used.add(candidate.lower())
    return candidate


@dataclass
class Track:
    """A GPX file of the OsmAnd tracks/ folder."""

    #: path relative to tracks/, with "/" separators, e.g. "rec/2026-12/2026-12-05_16-55_Sat.gpx"
    relative_path: str
    #: file size in bytes
    size: int
    #: last modification time (POSIX timestamp)
    modified: float

    @property
    def recorded(self) -> bool:
        """True for a track recorded by OsmAnd (tracks/rec/...)."""
        return is_recorded_track(self.relative_path)

    @property
    def layer_prefix(self) -> str:
        """Prefix of the GeoPackage layers created from this track."""
        return track_layer_prefix(self.relative_path)

    @property
    def modified_text(self) -> str:
        """Local date and time, sortable as text: "2026-12-05 16:55:00"."""
        return datetime.fromtimestamp(self.modified).strftime("%Y-%m-%d %H:%M:%S")


def _is_hidden(parts: Iterable[str]) -> bool:
    return any(part.startswith(".") for part in parts)


def find_tracks(osmand_root: Union[str, Path]) -> List[Track]:
    """Return every GPX file of tracks/ and of its sub-folders.

    Recorded tracks (tracks/rec/...) come first, then the other tracks; each group
    is sorted by path. Hidden files and folders (".something") are skipped.

    :param osmand_root: OsmAnd data folder (the one holding itinerary.gpx)
    :return: tracks; empty list if there is no tracks folder
    """
    tracks_dir = Path(osmand_root) / TRACKS_DIR
    if not tracks_dir.is_dir():
        return []
    tracks = []
    for path in tracks_dir.rglob("*"):
        relative = path.relative_to(tracks_dir)
        if _is_hidden(relative.parts) or path.suffix.lower() != ".gpx" or not path.is_file():
            continue
        stat = path.stat()
        tracks.append(Track(relative.as_posix(), stat.st_size, stat.st_mtime))
    return sorted(tracks, key=lambda t: (not t.recorded, t.relative_path.lower()))


def human_readable_size(size: int) -> str:
    """Format a size in bytes: "512 bytes", "12 KB", "3 MB"..."""
    units = [" bytes", " KB", " MB", " GB", " TB", " PB", " EB"]
    for unit in units[:-1]:
        if size < 1024:
            return f"{size}{unit}"
        size >>= 10
    return f"{size}{units[-1]}"


#: custom property of the layers created by the plugin: the file they come from,
#: relative to the OsmAnd folder (e.g. "tracks/rec/2026-12-05_15-05_Sat.gpx")
SOURCE_PROPERTY = "osmand_bridge/source"

#: GeoPackage layer suffixes of a GPX file (GDAL GPX layer names)
GPX_LAYER_SUFFIXES = ("waypoints", "routes", "tracks", "route_points", "track_points")


def already_imported(relative_paths: Iterable[str], project_layers: Iterable[tuple]) -> set:
    """Return the tracks of ``relative_paths`` that are already in the project.

    A track is in the project when one of its layers is:

    - by the ``SOURCE_PROPERTY`` set on the layers it creates (this version and later);
    - for projects made by former versions, by the GeoPackage layer name the plugin
      gives (``<prefix>_tracks``...), recorded tracks only: their names are dates,
      while other names (folders joined by "_") could match another file.

    :param relative_paths: paths relative to tracks/, e.g. "rec/2026-12-05_15-05_Sat.gpx"
    :param project_layers: (SOURCE_PROPERTY value or None, GeoPackage layer name or None)
        of every layer of the project
    :return: the paths of ``relative_paths`` already imported
    """
    sources, names = set(), set()
    for source, gpkg_layer in project_layers:
        if source:
            sources.add(source)
        if gpkg_layer:
            names.add(gpkg_layer.lower())
    found = set()
    for relative_path in relative_paths:
        if f"{TRACKS_DIR}/{relative_path}" in sources:
            found.add(relative_path)
        elif is_recorded_track(relative_path):
            prefix = track_layer_prefix(relative_path).lower()
            if any(f"{prefix}_{suffix}" in names for suffix in GPX_LAYER_SUFFIXES):
                found.add(relative_path)
    return found
