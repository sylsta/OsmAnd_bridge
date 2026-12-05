#! python3  # noqa: E265

"""Find the tracks recorded by OsmAnd.

OsmAnd saves recorded tracks in ``tracks/rec/`` and, when its "track storage
directory" setting is not the default, in monthly sub-folders such as
``tracks/rec/2026-12/`` (SavingTrackHelper). Both are listed here.

Pure Python: no QGIS import here, so that it can be unit tested.
"""

# standard
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Union

RECORDED_TRACKS_DIR = "tracks/rec"


@dataclass
class RecordedTrack:
    """A GPX file recorded by OsmAnd."""

    #: path relative to tracks/rec, with "/" separators, e.g. "2026-12/2026-12-05_16-55_Sat.gpx"
    relative_path: str
    #: file size in bytes
    size: int
    #: last modification time (POSIX timestamp)
    modified: float

    @property
    def modified_text(self) -> str:
        """Local date and time, sortable as text: "2026-12-05 16:55:00"."""
        return datetime.fromtimestamp(self.modified).strftime("%Y-%m-%d %H:%M:%S")


def find_recorded_tracks(osmand_root: Union[str, Path]) -> List[RecordedTrack]:
    """Return the GPX files of tracks/rec and of its sub-folders, sorted by path.

    :param osmand_root: OsmAnd data folder (the one holding itinerary.gpx)
    :return: recorded tracks; empty list if there is no tracks/rec folder
    """
    rec_dir = Path(osmand_root) / RECORDED_TRACKS_DIR
    if not rec_dir.is_dir():
        return []
    tracks = []
    for path in rec_dir.rglob("*"):
        if path.is_file() and path.suffix.lower() == ".gpx":
            stat = path.stat()
            tracks.append(RecordedTrack(path.relative_to(rec_dir).as_posix(), stat.st_size, stat.st_mtime))
    return sorted(tracks, key=lambda t: t.relative_path.lower())


def human_readable_size(size: int) -> str:
    """Format a size in bytes: "512 bytes", "12 KB", "3 MB"..."""
    units = [" bytes", " KB", " MB", " GB", " TB", " PB", " EB"]
    for unit in units[:-1]:
        if size < 1024:
            return f"{size}{unit}"
        size >>= 10
    return f"{size}{units[-1]}"
