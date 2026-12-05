#! python3  # noqa: E265

"""Find the OsmAnd favorites files.

OsmAnd (Android) stores favorites in the ``favorites/`` sub-folder of its data
folder, one GPX file per favorites group (FavouritesFileHelper):

- ``favorites.gpx``: favorites without group;
- ``favorites-<group>.gpx``: one file per group;
- ``favourites.gpx``: legacy name, still read by OsmAnd.

Backups and temporary files (``*.bak``, ``*.new``) are ignored, as OsmAnd does.

Pure Python: no QGIS import here, so that it can be unit tested.
"""

# standard
from pathlib import Path
from typing import List, Union

FAVORITES_DIR: str = "favorites"
FAV_FILE_PREFIX: str = "favorites"
FAV_GROUP_NAME_SEPARATOR: str = "-"
LEGACY_FAV_FILE_PREFIX: str = "favourites"
GPX_FILE_EXT: str = ".gpx"


def is_favorites_file_name(name: str) -> bool:
    """Tell whether a file name is an OsmAnd favorites file name.

    Same rule as OsmAnd's FavouritesFileHelper.isFavoritesFileName().

    :param name: file name, without folder
    :return: True for favorites.gpx, favorites-<group>.gpx and favourites.gpx
    """
    return (
        (name.startswith(FAV_FILE_PREFIX + FAV_GROUP_NAME_SEPARATOR) and name.endswith(GPX_FILE_EXT))
        or name == FAV_FILE_PREFIX + GPX_FILE_EXT
        or name == LEGACY_FAV_FILE_PREFIX + GPX_FILE_EXT
    )


def favorites_group_name(file_name: str) -> str:
    """Return the favorites group name stored in a file name ("" for no group).

    :param file_name: favorites file name, e.g. favorites-Restaurants.gpx
    :return: e.g. "Restaurants"; "" for favorites.gpx and favourites.gpx
    """
    stem = file_name[: -len(GPX_FILE_EXT)] if file_name.endswith(GPX_FILE_EXT) else file_name
    prefix = FAV_FILE_PREFIX + FAV_GROUP_NAME_SEPARATOR
    return stem[len(prefix) :] if stem.startswith(prefix) else ""


def find_favorites_files(osmand_root: Union[str, Path]) -> List[Path]:
    """Return the favorites files of an OsmAnd data folder.

    Order: favorites.gpx, then the group files sorted by group name, then the
    legacy favourites.gpx.

    :param osmand_root: OsmAnd data folder (the one holding itinerary.gpx)
    :return: paths of the favorites files; empty list if there is none
    """
    favorites_dir = Path(osmand_root) / FAVORITES_DIR
    if not favorites_dir.is_dir():
        return []

    def sort_key(path: Path):
        if path.name == FAV_FILE_PREFIX + GPX_FILE_EXT:
            rank = 0
        elif path.name == LEGACY_FAV_FILE_PREFIX + GPX_FILE_EXT:
            rank = 2
        else:
            rank = 1
        return rank, path.name.lower()

    files = [p for p in favorites_dir.iterdir() if p.is_file() and is_favorites_file_name(p.name)]
    return sorted(files, key=sort_key)
