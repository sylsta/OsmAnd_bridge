#! python3  # noqa: E265

"""OsmAnd data folder read on an MTP phone, copied only when needed (no QGIS needed).

When the import dialog finds the OsmAnd folder on a phone, it copies the small
files at once (favorites/ and itinerary.gpx) and only lists tracks/ and avnotes/:
the tracks and AV notes are copied by the import task, and only those selected.
"""

from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import PurePosixPath
from typing import Callable, Iterator, List, Optional, Tuple

from .tracks import RECORDED_SUBDIR, Track

#: copies a file of the phone (path on the device) to a local path
FetchFunction = Callable[[str, str], None]


def tracks_from_listing(listing: List[Tuple[str, Optional[int], Optional[float]]]) -> List[Track]:
    """Build the track list of tracks/ from a device listing (see MTPClient.walk_files).

    Only .gpx files are kept. Recorded tracks (rec/...) come first, then the other
    tracks, each group sorted by path, as find_tracks() does for a local folder.

    :param listing: (path relative to tracks/, size or None, modification time or None)
    """
    tracks = []
    for relative_path, size, modified in listing:
        path = PurePosixPath(relative_path)
        if path.suffix.lower() != ".gpx" or any(part.startswith(".") for part in path.parts):
            continue
        tracks.append(Track(relative_path, size if size is not None else -1, modified or 0.0))
    return sorted(tracks, key=lambda t: (t.relative_path.split("/")[0] != RECORDED_SUBDIR, t.relative_path.lower()))


@dataclass
class DeviceSource:
    """OsmAnd data folder found on an MTP device."""

    #: device identifier, as given to MTPClient
    device: str
    #: OsmAnd data folder on the device, e.g. "Internal storage/Android/media/net.osmand.plus/files"
    root: str
    #: local folder holding the copies of favorites/ and itinerary.gpx (and later of the tracks)
    local_root: str
    #: tracks found in tracks/ on the device, not copied
    tracks: List[Track] = field(default_factory=list)
    #: file names found in avnotes/ on the device, not copied
    avnotes: List[str] = field(default_factory=list)
    #: builds a new MTP client; called in the thread that uses it
    client_factory: Optional[Callable[[], object]] = None
    #: prepares / releases a thread for MTP access (COM on Windows)
    thread_init: Callable[[], None] = lambda: None
    thread_done: Callable[[], None] = lambda: None

    def device_path(self, relative_path: str) -> str:
        """Path on the device of a file of the OsmAnd folder, e.g. "tracks/rec/a.gpx"."""
        return f"{self.root.rstrip('/')}/{relative_path}"

    @contextmanager
    def session(self) -> Iterator[FetchFunction]:
        """Open the device in the current thread and yield a function copying its files.

        To be used in the thread that copies (e.g. in QgsTask.run()): the MTP client
        is created, used and closed there.
        """
        self.thread_init()
        client = None
        try:
            client = self.client_factory()

            def fetch(relative_path: str, local_path: str) -> None:
                client.copy_from_device_to_exact(self.device, self.device_path(relative_path), local_path)

            yield fetch
        finally:
            if client is not None and hasattr(client, "close"):
                client.close()
            self.thread_done()
