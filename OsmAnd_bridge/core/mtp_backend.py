#! python3  # noqa: E265

"""MTP access module of the current system, loaded at first use of the device mode.

- Linux: extra_packages/mtp_access_kio_gvfs (KIO or gvfs, through their commands).
- Windows: extra_packages/mtp_access_windows (Windows Portable Devices API), which
  needs comtypes. comtypes is shipped with the plugin (extra_packages/vendor): it is
  used only when no comtypes is installed in the Python of QGIS, so that an
  installed version always comes first.
- macOS: none, MacDroid mounts the phone as a folder.

Loading the module only when the device mode is used keeps QGIS start-up fast:
on Windows, comtypes generates the WPD interfaces the first time.
"""

import importlib
import importlib.util
import platform
import sys
from pathlib import Path
from typing import Callable, NamedTuple

#: third-party packages shipped with the plugin (comtypes)
VENDOR_DIR = Path(__file__).resolve().parents[1] / "extra_packages" / "vendor"

# modules relative to the plugin package (its folder name may differ from "OsmAnd_bridge")
_MODULES = {
    "Linux": "..extra_packages.mtp_access_kio_gvfs.mtp_access_kio_gvfs",
    "Windows": "..extra_packages.mtp_access_windows.mtp_access_windows",
}


class MtpBackend(NamedTuple):
    """What the plugin uses from an MTP access module."""

    #: client class: MTPClient()
    client_class: Callable
    #: prepare / release a thread for MTP access (COM on Windows)
    thread_init: Callable[[], None]
    thread_done: Callable[[], None]


def use_vendored_packages() -> None:
    """Make the comtypes shipped with the plugin importable, if none is installed.

    The vendor folder is appended to sys.path (not prepended): an installed comtypes
    is found first. comtypes must be importable as "comtypes": the modules it
    generates for the WPD interfaces import it under that name.
    """
    if importlib.util.find_spec("comtypes") is None and str(VENDOR_DIR) not in sys.path:
        sys.path.append(str(VENDOR_DIR))


def load_mtp_backend(system: str = None) -> MtpBackend:
    """Import the MTP access module of the system.

    :param system: platform.system() value; the current system by default
    :raises ImportError: no module for this system, or its import failed (the
        message holds the cause, e.g. a missing Windows DLL)
    """
    system = system or platform.system()
    if system not in _MODULES:
        raise ImportError(f"no MTP access module for {system}")
    if system == "Windows":
        use_vendored_packages()
    try:
        module = importlib.import_module(_MODULES[system], __package__)
    except ImportError:
        raise
    except Exception as err:  # e.g. COM or DLL errors while comtypes reads the WPD type library
        raise ImportError(f"{type(err).__name__}: {err}") from err
    return MtpBackend(module.MTPClient, module.thread_init, module.thread_done)
