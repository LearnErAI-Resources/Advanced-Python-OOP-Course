"""A scratch workspace, first attempt: it relies on __del__ (to fix)."""

import shutil
import tempfile
from pathlib import Path


class TempWorkspace:
    """A scratch folder that should be removed when the work is done."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def close(self) -> None:
        """Remove the folder."""
        shutil.rmtree(self.path)          # a second call raises FileNotFoundError

    def is_closed(self) -> bool:
        return not self.path.exists()

    def __del__(self) -> None:
        self.close()                      # late, maybe never, and fails after close()


def open_workspace(prefix: str = "ingest-") -> TempWorkspace:
    """Create the folder (the I/O), then wrap it."""
    return TempWorkspace(Path(tempfile.mkdtemp(prefix=prefix)))
