"""A scratch workspace that always cleans up after itself."""

import shutil
import tempfile
import weakref
from pathlib import Path


class TempWorkspace:
    """A scratch folder removed by close(), or when the object is collected."""

    def __init__(self, path: Path) -> None:
        self.path = path
        # Arguments reference the path, never self: the object can be collected.
        self._finalizer = weakref.finalize(
            self, shutil.rmtree, path, ignore_errors=True
        )

    def close(self) -> None:
        """Remove the folder now; later calls do nothing."""
        self._finalizer()

    def is_closed(self) -> bool:
        return not self._finalizer.alive


def open_workspace(prefix: str = "ingest-") -> TempWorkspace:
    """Create the folder (the I/O), then wrap it."""
    return TempWorkspace(Path(tempfile.mkdtemp(prefix=prefix)))
