#! python3  # noqa: E265

"""Find the OsmAnd data folder(s) on an Android device.

The search works the same way for every platform: it only needs a function
that lists the entries of a folder, given its path relative to the device root
("" being the device root itself):

- Linux / Windows: ``lambda path: client.list_folder(device, path)`` (MTP)
- macOS: ``lambda path: os.listdir(os.path.join(mount_point, path))`` (MacDroid)

Pure Python: no QGIS import here, so that it can be unit tested.
"""

# standard
from dataclasses import dataclass, field
from typing import Callable, List, Optional, Tuple

# Folders, under each storage, where Android apps keep their files
ANDROID_APP_DIRS: Tuple[str, ...] = ("Android/data", "Android/media", "Android/obb")

# OsmAnd package names start with this prefix (net.osmand, net.osmand.plus...)
OSMAND_PACKAGE_PREFIX: str = "net.osmand"

# Entries proving that a folder holds user data.
# "voice" is left out on purpose: it is installed with the app and proves nothing.
OSMAND_USER_DATA_MARKERS: Tuple[str, ...] = ("tracks", "favorites", "avnotes", "itinerary.gpx")

ListFolder = Callable[[str], List[str]]


@dataclass
class OsmandCandidate:
    """A folder of the device that looks like an OsmAnd data folder."""

    #: path relative to the device root, e.g. "Internal storage/Android/media/net.osmand.plus/files"
    path: str
    #: user data markers found in the folder, in OSMAND_USER_DATA_MARKERS order
    markers: Tuple[str, ...] = field(default_factory=tuple)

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


def find_osmand_candidates(list_folder: ListFolder) -> List[OsmandCandidate]:
    """Return every OsmAnd data folder holding user data, best first.

    For each storage root, list Android/data, Android/media and Android/obb, keep
    every sub-folder whose name starts with ``net.osmand`` and check the content
    of its ``files`` folder. Folders without any user data marker are dropped.

    Candidates are sorted by score (number of markers found), best first; ties keep
    the discovery order (storage roots order, then data, media, obb).

    :param list_folder: function returning the entry names of a device folder
    :return: candidates, best first; empty list if nothing was found
    """
    candidates: List[OsmandCandidate] = []

    for root in _storage_roots(list_folder):
        for app_dir in ANDROID_APP_DIRS:
            parent = join_device_path(root, app_dir)
            for package in _safe_list(list_folder, parent):
                if not package.lower().startswith(OSMAND_PACKAGE_PREFIX):
                    continue
                files_dir = join_device_path(parent, package, "files")
                contents = {name.lower() for name in _safe_list(list_folder, files_dir)}
                markers = tuple(m for m in OSMAND_USER_DATA_MARKERS if m in contents)
                if markers:
                    candidates.append(OsmandCandidate(path=files_dir, markers=markers))

    # sorted() is stable: ties keep the discovery order
    return sorted(candidates, key=lambda c: c.score, reverse=True)


def best_osmand_candidate(list_folder: ListFolder) -> Optional[OsmandCandidate]:
    """Return the most likely OsmAnd data folder, or None."""
    candidates = find_osmand_candidates(list_folder)
    return candidates[0] if candidates else None
