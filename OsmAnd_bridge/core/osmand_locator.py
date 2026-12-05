#! python3  # noqa: E265

"""Find the OsmAnd data folder(s) on an Android device.

The search works the same way for every platform: it only needs a function
that lists the entries of a folder, given its path relative to the device root
("" being the device root itself):

- Linux / Windows: ``lambda path: client.list_folder(device, path)`` (MTP)
- macOS: ``lambda path: os.listdir(os.path.join(mount_point, path))`` (MacDroid)

and, to sort several candidates, a function returning the modification time of
a file (POSIX timestamp, or None if unknown):

- Linux / Windows: ``lambda path: client.get_modification_time(device, path)``
- macOS: ``lambda path: os.path.getmtime(os.path.join(mount_point, path))``

Pure Python: no QGIS import here, so that it can be unit tested.
"""

# standard
from dataclasses import dataclass, field
from datetime import datetime
from typing import Callable, Dict, List, Optional, Tuple

# Folders, under each storage, where Android apps keep their files
ANDROID_APP_DIRS: Tuple[str, ...] = ("Android/data", "Android/media", "Android/obb")

# OsmAnd package names start with this prefix (net.osmand, net.osmand.plus...)
OSMAND_PACKAGE_PREFIX: str = "net.osmand"

# Entries proving that a folder holds user data.
# "voice" is left out on purpose: it is installed with the app and proves nothing.
OSMAND_USER_DATA_MARKERS: Tuple[str, ...] = ("tracks", "favorites", "avnotes", "itinerary.gpx")

# Entry that must exist in the OsmAnd data folder.
# OsmAnd (Android) writes itinerary.gpx (map markers) at every start-up, in its
# current data folder, even when there is no marker: AppInitializer calls
# MapMarkersHelper.syncAllGroups(), which saves ItineraryDataHelper.FILE_TO_SAVE
# into app.getAppPath(null). A folder without it has never been OsmAnd's data
# folder (e.g. a copy of some of its sub-folders).
OSMAND_REQUIRED_MARKER: str = "itinerary.gpx"

ListFolder = Callable[[str], List[str]]
GetModificationTime = Callable[[str], Optional[float]]


@dataclass
class OsmandCandidate:
    """A folder of the device that looks like an OsmAnd data folder."""

    #: path relative to the device root, e.g. "Internal storage/Android/media/net.osmand.plus/files"
    path: str
    #: user data markers found in the folder, in OSMAND_USER_DATA_MARKERS order
    markers: Tuple[str, ...] = field(default_factory=tuple)
    #: itinerary.gpx path relative to the device root, with its actual case
    itinerary_path: str = ""
    #: itinerary.gpx modification time (POSIX timestamp), None if not read or unknown.
    #: OsmAnd rewrites this file at every start-up: the most recent one is the folder in use.
    itinerary_modified: Optional[float] = None

    @property
    def score(self) -> int:
        """The more user data markers, the more likely it is the folder in use."""
        return len(self.markers)

    @property
    def package(self) -> str:
        """OsmAnd package name, e.g. net.osmand.plus."""
        parts = self.path.split("/")
        return parts[-2] if len(parts) >= 2 else ""


def join_device_path(*parts: str) -> str:
    """Join path parts with '/', ignoring empty parts and duplicate separators."""
    return "/".join(p.strip("/") for p in parts if p and p.strip("/"))


def _safe_list(list_folder: ListFolder, path: str) -> List[str]:
    """List a folder; return [] if it does not exist or cannot be read."""
    try:
        return list(list_folder(path) or [])
    except Exception:
        return []


def _storage_roots(list_folder: ListFolder) -> List[str]:
    """Return the storage roots of the device.

    On MTP devices the device root holds the storages ("Internal shared storage",
    SD card...). A mount point may also expose the storage content directly: in
    that case the device root itself ("") is a storage root.
    """
    top = _safe_list(list_folder, "")
    roots = []
    if any(name.lower() == "android" for name in top):
        roots.append("")
    roots.extend(name for name in top if name.lower() != "android" and not name.startswith("."))
    return roots


def find_osmand_candidates(
    list_folder: ListFolder, get_modification_time: Optional[GetModificationTime] = None
) -> List[OsmandCandidate]:
    """Return every OsmAnd data folder of the device, the most likely first.

    For each storage root, list Android/data, Android/media and Android/obb, keep
    every sub-folder whose name starts with ``net.osmand`` and check the content
    of its ``files`` folder. Folders without ``itinerary.gpx`` (see
    OSMAND_REQUIRED_MARKER) are dropped, even if other OsmAnd folders exist.

    When several candidates are found and ``get_modification_time`` is given,
    the modification time of each ``itinerary.gpx`` is read: OsmAnd rewrites it at
    every start-up, so the most recent one is the folder in use. Candidates are
    then sorted by that date, most recent first; candidates whose date is unknown
    come last. Ties (or no date at all) are sorted by score (number of markers),
    then keep the discovery order (storage roots order, then data, media, obb).

    :param list_folder: function returning the entry names of a device folder
    :param get_modification_time: function returning the modification time of a
        device file (POSIX timestamp or None); only called with several candidates
    :return: candidates, most likely first; empty list if nothing was found
    """
    candidates: List[OsmandCandidate] = []

    for root in _storage_roots(list_folder):
        for app_dir in ANDROID_APP_DIRS:
            parent = join_device_path(root, app_dir)
            for package in _safe_list(list_folder, parent):
                if not package.lower().startswith(OSMAND_PACKAGE_PREFIX):
                    continue
                files_dir = join_device_path(parent, package, "files")
                # lower case name -> actual name
                contents = {name.lower(): name for name in _safe_list(list_folder, files_dir)}
                markers = tuple(m for m in OSMAND_USER_DATA_MARKERS if m in contents)
                if OSMAND_REQUIRED_MARKER in markers:
                    itinerary_path = join_device_path(files_dir, contents[OSMAND_REQUIRED_MARKER])
                    candidates.append(OsmandCandidate(path=files_dir, markers=markers, itinerary_path=itinerary_path))

    if len(candidates) > 1 and get_modification_time is not None:
        for candidate in candidates:
            candidate.itinerary_modified = _safe_modification_time(get_modification_time, candidate.itinerary_path)

    def sort_key(candidate: OsmandCandidate):
        has_date = candidate.itinerary_modified is not None
        return (has_date, candidate.itinerary_modified or 0.0, candidate.score)

    # sorted() is stable: ties keep the discovery order
    return sorted(candidates, key=sort_key, reverse=True)


def _safe_modification_time(get_modification_time: GetModificationTime, path: str) -> Optional[float]:
    """Read a modification time; return None if it fails or is not a number."""
    try:
        value = get_modification_time(path)
        return float(value) if value is not None else None
    except Exception:
        return None


def format_modification_time(timestamp: Optional[float], date_format: str = "%Y-%m-%d %H:%M") -> str:
    """Format a POSIX timestamp in local time; "" if None or invalid."""
    if timestamp is None:
        return ""
    try:
        return datetime.fromtimestamp(timestamp).strftime(date_format)
    except (OverflowError, OSError, ValueError):
        return ""


def describe_candidate(
    candidate: OsmandCandidate,
    marker_labels: Optional[Dict[str, str]] = None,
    date_label: str = "used on",
) -> str:
    """Return a one-line description of a candidate, e.g. for a selection list.

    :param candidate: the candidate to describe
    :param marker_labels: display (translated) label of each marker; the marker
        name is used when a label is missing
    :param date_label: (translated) text put before the itinerary.gpx date
    :return: e.g. "Internal/Android/media/net.osmand.plus/files  (tracks, favorites)  - used on 2026-12-05 16:30"
    """
    labels = marker_labels or {}
    content = ", ".join(labels.get(m, m) for m in candidate.markers)
    description = f"{candidate.path}  ({content})"
    date = format_modification_time(candidate.itinerary_modified)
    if date:
        description += f"  - {date_label} {date}"
    return description


def best_osmand_candidate(
    list_folder: ListFolder, get_modification_time: Optional[GetModificationTime] = None
) -> Optional[OsmandCandidate]:
    """Return the most likely OsmAnd data folder, or None."""
    candidates = find_osmand_candidates(list_folder, get_modification_time)
    return candidates[0] if candidates else None
