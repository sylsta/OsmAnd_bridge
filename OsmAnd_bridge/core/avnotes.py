#! python3  # noqa: E265

"""Read the location of OsmAnd audio / video / photo notes from their file name.

OsmAnd stores no location inside the media file: it is encoded in the file name
as an OpenStreetMap short link (zoom 15: 8 characters followed by "--"). This
module is a port of OsmAnd's MediaFileNameFormat (OsmAnd-shared), which accepts
two naming schemes:

- current: ``<Type>_<yyyy-MM-dd_HH-mm-ss>[_<shortlink>][_<N>].<ext>``
  e.g. ``Photo_2026-12-05_16-55-00_xVygQgkE--.jpg``, ``Audio_2026-12-05_16-55-00.3gp``
  (no short link when the note was taken without location);
- legacy: ``<shortlink>.<N>.<ext>`` or ``<shortlink>-<N>.<ext>``
  e.g. ``xVygQgkE--.1.jpg``.

In both schemes the user may add a description in front of the name, separated
by a space (or "_" for legacy names): ``Mon rond-point xVygQgkE--.1.jpg``.

Pure Python: no QGIS import here, so that it can be unit tested.
"""

# standard
import os
import re
import shutil
from dataclasses import dataclass
from datetime import datetime
from typing import Optional, Tuple

from .shortcode import decode_short_code

# OsmAnd MediaType.fromExtension(); value: (OsmAnd type name, plugin layer)
_MEDIA_TYPES = {
    "Photo": ("picture", ("jpg", "jpeg", "png", "gif", "webp", "bmp", "heic", "heif", "svg", "tif", "tiff")),
    "Video": ("video", ("mp4", "m4v", "mov", "avi", "mkv", "webm")),
    "Audio": ("audio", ("3gp", "3gpp", "3ga", "mp3", "m4a", "aac", "wav", "ogg", "oga", "opus", "amr")),
}
_EXTENSIONS = {ext: (type_name, layer) for type_name, (layer, exts) in _MEDIA_TYPES.items() for ext in exts}

DATE_TIME_FORMAT = "%Y-%m-%d_%H-%M-%S"  # OsmAnd "yyyy-MM-dd_HH-mm-ss"
_DATE_TIME_LENGTH = len("yyyy-MM-dd_HH-mm-ss")
SHORT_LINK_LENGTH = 10
_DIGITS = re.compile(r"[0-9]+")


@dataclass
class AvNoteName:
    """What the file name of an OsmAnd AV note tells."""

    #: plugin layer: "audio", "video" or "picture"
    media_type: str
    #: OSM short link (e.g. "xVygQgkE--"), None if the note has no location
    short_link: Optional[str] = None
    #: description added by the user in OsmAnd, "" if none
    description: str = ""
    #: capture date written in the name (current scheme only), None otherwise
    date: Optional[datetime] = None

    @property
    def location(self) -> Optional[Tuple[float, float]]:
        """(longitude, latitude) decoded from the short link, None without short link."""
        if not self.short_link:
            return None
        lat, lon, _ = decode_short_code(self.short_link)
        return lon, lat


def media_type_from_file_name(file_name: str) -> Optional[str]:
    """Return "audio", "video" or "picture" from the file extension, None if not a media file."""
    _, dot, extension = file_name.rpartition(".")
    if not dot:
        return None
    entry = _EXTENSIONS.get(extension.lower())
    return entry[1] if entry else None


def parse_avnote_file_name(file_name: str) -> Optional[AvNoteName]:
    """Parse the file name of an OsmAnd AV note.

    :param file_name: file name, without folder
    :return: parsed name, or None if this is not an AV note file name OsmAnd would recognise
    """
    _, dot, extension = file_name.rpartition(".")
    entry = _EXTENSIONS.get(extension.lower()) if dot else None
    if entry is None:
        return None
    type_name, media_type = entry

    parsed = _parse_current_name(file_name, type_name, media_type)
    if parsed is None:
        parsed = _parse_legacy_name(file_name, media_type)
    return parsed


def _parse_suffix(file_name: str, start: int, end: int) -> int:
    """Number between start (separator index) and end; 0 if none (OsmAnd parseSuffix)."""
    if start < 0:
        return 0
    text = file_name[start + 1 : end]
    if not _DIGITS.fullmatch(text):
        return 0
    return int(text)


def _is_short_link(short_link: str) -> bool:
    return len(short_link) == SHORT_LINK_LENGTH and short_link.endswith("--")


def _description(file_name: str, description_end: int) -> str:
    return file_name[:description_end] if description_end >= 0 else ""


def _parse_current_name(file_name: str, type_name: str, media_type: str) -> Optional[AvNoteName]:
    """``[<description> ]<Type>_<yyyy-MM-dd_HH-mm-ss>[_<shortlink>][_<N>].<ext>``"""
    prefix = f"{type_name}_"
    prefix_start = file_name.rfind(prefix)
    if prefix_start < 0 or (prefix_start > 0 and file_name[prefix_start - 1] != " "):
        return None
    extension_separator = file_name.rfind(".")
    date_start = prefix_start + len(prefix)
    date_end = date_start + _DATE_TIME_LENGTH
    if extension_separator < date_end:
        return None
    try:
        date = datetime.strptime(file_name[date_start:date_end], DATE_TIME_FORMAT)
    except ValueError:
        return None

    description_end = prefix_start - 1
    suffix_separator = file_name.rfind("_", 0, extension_separator)
    suffix = _parse_suffix(file_name, suffix_separator, extension_separator)
    short_link_end = suffix_separator if suffix > 0 else extension_separator
    if short_link_end == date_end:  # no location
        return AvNoteName(media_type, None, _description(file_name, description_end), date)

    short_link_start = short_link_end - SHORT_LINK_LENGTH
    if short_link_start != date_end + 1 or file_name[date_end] != "_":
        return None
    short_link = file_name[short_link_start:short_link_end]
    if not _is_short_link(short_link):
        return None
    return AvNoteName(media_type, short_link, _description(file_name, description_end), date)


def _parse_legacy_name(file_name: str, media_type: str) -> Optional[AvNoteName]:
    """``[<description> ]<shortlink>.<N>.<ext>`` or ``[<description> ]<shortlink>-<N>.<ext>``"""
    extension_separator = file_name.rfind(".")
    suffix_separator = file_name.rfind(".", 0, extension_separator) if extension_separator > 0 else -1
    suffix = _parse_suffix(file_name, suffix_separator, extension_separator)
    if suffix == 0:
        suffix_separator = file_name.rfind("-", 0, extension_separator) if extension_separator > 0 else -1
        suffix = _parse_suffix(file_name, suffix_separator, extension_separator)
    if suffix == 0 or suffix_separator < SHORT_LINK_LENGTH:
        return None

    short_link_start = suffix_separator - SHORT_LINK_LENGTH
    short_link = file_name[short_link_start:suffix_separator]
    description_end = short_link_start - 1
    if description_end >= 0 and file_name[description_end] not in (" ", "_"):
        return None
    if not _is_short_link(short_link):
        return None
    return AvNoteName(media_type, short_link, _description(file_name, description_end))


def copy_note_file(source: str, destination: str) -> None:
    """Copy an AV note file into the destination folder.

    Nothing is copied when both paths are the same file: it happens when the chosen
    destination folder is the OsmAnd folder itself (``<destination>/avnotes`` is then
    the source folder), and copying a file onto itself fails (shutil.SameFileError).

    :param source: note file in the OsmAnd avnotes folder
    :param destination: path of the copy, ``<destination folder>/avnotes/<file name>``
    """
    if os.path.exists(destination) and os.path.samefile(source, destination):
        return
    shutil.copy(source, destination)
