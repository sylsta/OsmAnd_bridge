#! python3  # noqa: E265

"""Import of the OsmAnd files in the background (QgsTask).

QGIS stays usable during the import: the files are copied from the phone (if
needed) and written into the GeoPackage in a QGIS task, shown in the task
manager of the status bar, with its progress and a cancel button. The layers are
then added to the project in the main thread, when the task has finished.
"""

import os
import traceback
from contextlib import nullcontext
from dataclasses import dataclass, field
from typing import Callable, FrozenSet, List, Optional

from qgis.core import Qgis, QgsTask

from ..toolbelt.log_handler import PlgLogger
from .already_imported import file_sha1
from .avnotes import copy_note_file, media_type_from_file_name
from .device_source import DeviceSource
from .import_process import (
    GPX_KIND_FAVORITES,
    GPX_KIND_ITINERARY,
    ImportedLayer,
    select_avnotes,
    write_avnotes,
    write_gpx_layers,
)

JOB_AVNOTES = "avnotes"
#: kinds of files whose content is fingerprinted (see core.already_imported)
FINGERPRINTED_KINDS = (GPX_KIND_FAVORITES, GPX_KIND_ITINERARY)


@dataclass
class ImportJob:
    """A file (or the AV notes folder) to import."""

    #: GPX_KIND_TRACK, GPX_KIND_FAVORITES, GPX_KIND_ITINERARY, or JOB_AVNOTES
    kind: str
    #: path relative to the OsmAnd folder, shown to the user, e.g. "tracks/rec/a.gpx"
    label: str
    #: local file (copied there first from the phone, if ``from_device``)
    local_path: str
    #: GeoPackage layer name prefix (GPX files)
    prefix: str = ""
    #: True when the file must be copied from the phone first
    from_device: bool = False
    #: AV notes: names of the note files already in the project, not imported again
    skip_names: FrozenSet[str] = frozenset()


@dataclass
class ImportOutcome:
    """What the task did, read in the main thread when it has finished."""

    layers: List[ImportedLayer] = field(default_factory=list)
    #: labels of the jobs that failed
    failed: List[str] = field(default_factory=list)
    #: AV notes without location in their file name
    avnotes_without_location: List[str] = field(default_factory=list)
    cancelled: bool = False


class OsmAndImportTask(QgsTask):
    """Copy (from the phone) and write the OsmAnd files into the GeoPackage."""

    def __init__(
        self,
        description: str,
        jobs: List[ImportJob],
        dest_gpkg: str,
        dest_dir: str,
        transform_context,
        device_source: Optional[DeviceSource] = None,
        on_finished: Optional[Callable[["OsmAndImportTask"], None]] = None,
        skip_layers: tuple = (),
    ):
        try:
            can_cancel = QgsTask.Flag.CanCancel
        except AttributeError:  # older PyQGIS: unscoped enum
            can_cancel = QgsTask.CanCancel
        super().__init__(description, can_cancel)
        self.jobs = jobs
        self.dest_gpkg = dest_gpkg
        self.dest_dir = dest_dir
        self.transform_context = transform_context
        self.device_source = device_source
        self.on_finished = on_finished
        #: GDAL GPX layers not imported, e.g. ("track_points",) (plugin settings)
        self.skip_layers = tuple(skip_layers)
        self.outcome = ImportOutcome()
        #: label of the job being processed, for the progress message
        self.current_label = ""
        #: number of jobs processed (imported or failed)
        self.processed = 0

    def run(self) -> bool:
        """Background thread: never touch the project or the user interface here."""
        needs_device = self.device_source is not None and any(job.from_device for job in self.jobs)
        try:
            with self.device_source.session() if needs_device else nullcontext(None) as fetch:
                for index, job in enumerate(self.jobs):
                    if self.isCanceled():
                        self.outcome.cancelled = True
                        break
                    self.current_label = job.label
                    try:
                        layers = self._run_job(job, fetch)
                        # favorites and itinerary change over time: their content is fingerprinted
                        sha1 = file_sha1(job.local_path) if job.kind in FINGERPRINTED_KINDS else None
                        for layer in layers:
                            layer.source = job.label
                            layer.source_sha1 = sha1 or ""
                        self.outcome.layers.extend(layers)
                    except Exception as err:
                        PlgLogger.log(
                            message=f"{job.label}: {type(err).__name__}: {err}\n{traceback.format_exc()}",
                            log_level=Qgis.Critical,
                        )
                        self.outcome.failed.append(job.label)
                    self.processed = index + 1
                    self.setProgress(100.0 * self.processed / len(self.jobs))
        except Exception as err:  # the phone could not be opened
            PlgLogger.log(
                message=f"{type(err).__name__}: {err}\n{traceback.format_exc()}",
                log_level=Qgis.Critical,
            )
            self.outcome.failed.extend(job.label for job in self.jobs[self.processed :])
        return True

    def _run_job(self, job: ImportJob, fetch) -> List[ImportedLayer]:
        if job.kind == JOB_AVNOTES:
            return self._run_avnotes(job, fetch)
        if job.from_device:
            os.makedirs(os.path.dirname(job.local_path), exist_ok=True)
            fetch(job.label, job.local_path)
        return write_gpx_layers(
            job.local_path, job.prefix, job.kind, self.dest_gpkg, self.transform_context, self.skip_layers
        )

    def _run_avnotes(self, job: ImportJob, fetch) -> List[ImportedLayer]:
        if job.from_device:
            names = list(self.device_source.avnotes)

            def copy_file(name: str, destination: str) -> None:
                fetch(f"{job.label}/{name}", destination)

        else:
            folder = job.local_path
            names = (
                [n for n in os.listdir(folder) if os.path.isfile(os.path.join(folder, n))]
                if os.path.isdir(folder)
                else []
            )

            def copy_file(name: str, destination: str) -> None:
                copy_note_file(os.path.join(folder, name), destination)

        # notes already in the project are not imported again (nor copied from the phone)
        names = [n for n in names if n not in job.skip_names]
        notes, no_location = select_avnotes(n for n in names if media_type_from_file_name(n))
        self.outcome.avnotes_without_location.extend(no_location)
        not_copied = []
        layers = write_avnotes(
            notes, copy_file, self.dest_dir, self.dest_gpkg, self.transform_context, failed=not_copied
        )
        # reported with the other files that could not be imported
        self.outcome.failed.extend(f"{job.label}/{name}" for name in not_copied)
        return layers

    def finished(self, result: bool) -> None:
        """Main thread, once run() has returned (or the task was cancelled before starting)."""
        if self.isCanceled():
            self.outcome.cancelled = True
        if self.on_finished is not None:
            self.on_finished(self)
