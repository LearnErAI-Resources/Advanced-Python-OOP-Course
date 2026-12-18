"""Versioned config with backward-compatible loading (STARTER - incomplete).

``ingest`` jobs are described by JSON files written over three years, in
three formats:

- version 1 (no "version" key): {"source": "...", "batch": 500, "gzip": true}
- version 2: {"version": 2, "source": "...", "batch_size": 500,
  "compression": "gzip"}
- version 3, current: {"version": 3, "sources": ["..."], "batch_size": 500,
  "compression": "gzip", "retries": 3}

Every file must keep loading; saving always writes version 3.
"""

from dataclasses import dataclass
from typing import Any


@dataclass
class JobConfig:
    """The current (version 3) job configuration."""

    sources: list[str]
    batch_size: int = 500
    compression: str = "none"
    retries: int = 3


def load_config(data: dict[str, Any]) -> JobConfig:
    """Build a JobConfig from a dict in any supported version."""
    data.pop("version", None)
    return JobConfig(**data)


def dump_config(config: JobConfig) -> dict[str, Any]:
    """A JSON-ready dict in the current version."""
    raise NotImplementedError
