"""The characterization harness of the previous exercise (reference solution), given.

The tests use it to run legacy.py and the code under test in the same way.
"""

import io
import os
from collections.abc import Callable, Iterator, Mapping
from contextlib import contextmanager, redirect_stdout
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType, SimpleNamespace
from typing import Any


# [start:snapshot]
@dataclass(frozen=True, slots=True, kw_only=True)
class Snapshot:
    """Everything a run of the importer lets the outside world see."""

    code: int | None                # what process() returned
    printed: str                    # what it printed
    raised: str | None              # an exception that escaped it, if any
    output: str | None              # orders file content, None when absent
    rejects: str | None             # rejects file content, None when absent
# [end:snapshot]


# [start:environment]
LEGACY_VARIABLES = ("INGEST_MIN_AMOUNT", "INGEST_OUTPUT", "INGEST_REJECTS")


@contextmanager
def legacy_environment(values: Mapping[str, str]) -> Iterator[None]:
    """Give the three legacy variables exactly `values`, then restore them."""
    saved = {name: os.environ.get(name) for name in LEGACY_VARIABLES}
    try:
        for name in LEGACY_VARIABLES:
            if name in values:
                os.environ[name] = values[name]
            else:
                os.environ.pop(name, None)       # the machine's value must not leak in
        yield
    finally:
        for name, value in saved.items():
            if value is None:
                os.environ.pop(name, None)       # it was absent: absent again
            else:
                os.environ[name] = value
# [end:environment]


Run = Callable[[Any, str], int]
Target = ModuleType | SimpleNamespace     # anything with Settings and IngestManager


def run_process(manager: Any, path: str) -> int:
    """The default way to run the importer: manager.process(path)."""
    return int(manager.process(path))


# [start:harness]
def snapshot(target: Target, text: str | None, *, environ: Mapping[str, str],
             folder: Path, run: Run = run_process) -> Snapshot:
    """Run target.IngestManager on `text` in `folder`, isolated, and record it all."""
    if {"INGEST_OUTPUT", "INGEST_REJECTS"} & environ.keys():
        raise ValueError("the harness chooses the output paths, inside `folder`")
    source = folder / "orders.csv"
    output, rejects = folder / "orders.jsonl", folder / "rejects.txt"
    if text is not None:                         # None: the missing-file case
        source.write_text(text, encoding="utf-8")
    printed = io.StringIO()
    code: int | None = None
    raised: str | None = None
    values = {**environ, "INGEST_OUTPUT": str(output), "INGEST_REJECTS": str(rejects)}
    with legacy_environment(values):             # 3. environment restored last
        target.Settings._instance = None
        try:
            manager = target.IngestManager.__new__(target.IngestManager)
            try:
                with redirect_stdout(printed):
                    manager.__init__()           # two steps: we keep the object
                    code = run(manager, str(source))   # even if __init__ fails
            except Exception as error:           # part of the observed behavior
                raised = f"{type(error).__name__}: {error}"
            finally:
                close_handles(manager)           # 1. handles first
        finally:
            target.Settings._instance = None     # 2. then the singleton
    return Snapshot(code=code, printed=printed.getvalue(), raised=raised,
                    output=read_or_none(output), rejects=read_or_none(rejects))
# [end:harness]


# [start:cleanup]
def close_handles(manager: Any) -> None:
    """Close the files the legacy left open; closing also flushes them."""
    for name in ("out", "rejects_file"):
        file = getattr(manager, name, None)      # __init__ may have stopped halfway
        if file is not None and not file.closed:
            file.close()


def read_or_none(path: Path) -> str | None:
    return path.read_text(encoding="utf-8") if path.is_file() else None
# [end:cleanup]
