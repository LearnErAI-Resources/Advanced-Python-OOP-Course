"""Versioned config with backward-compatible loading (REFERENCE SOLUTION)."""

import dataclasses
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any

CURRENT_VERSION = 3
COMPRESSIONS = ("none", "gzip", "zstd")


@dataclass(frozen=True, slots=True, kw_only=True)
class JobConfig:
    """The current (version 3) job configuration."""

    sources: tuple[str, ...]
    batch_size: int = 500
    compression: str = "none"
    retries: int = 3

    def __post_init__(self) -> None:
        object.__setattr__(self, "sources", tuple(self.sources))
        if not self.sources:
            raise ValueError("at least one source is required")
        if self.batch_size < 1 or self.retries < 0:
            raise ValueError("batch_size must be >= 1 and retries >= 0")
        if self.compression not in COMPRESSIONS:
            raise ValueError(f"compression must be one of {COMPRESSIONS}")


# [start:core]
def _reject_both(data: dict[str, Any], old: str, new: str) -> None:
    if old in data and new in data:           # never pick one value silently
        raise ValueError(f"conflicting settings: {old!r} and {new!r}")


def _v1_to_v2(data: dict[str, Any]) -> dict[str, Any]:
    _reject_both(data, "batch", "batch_size")
    _reject_both(data, "gzip", "compression")
    data.setdefault("batch_size", data.pop("batch", 500))
    if "compression" not in data:
        data["compression"] = "gzip" if data.pop("gzip", False) else "none"
    return data


def _v2_to_v3(data: dict[str, Any]) -> dict[str, Any]:
    _reject_both(data, "source", "sources")
    if "sources" in data:
        raise ValueError("'sources' is a version 3 setting: version 2 expects 'source'")
    data["sources"] = [data.pop("source")] if "source" in data else []
    return data


MIGRATIONS: dict[int, Callable[[dict[str, Any]], dict[str, Any]]] = {
    1: _v1_to_v2, 2: _v2_to_v3}
FIELDS = {field.name for field in dataclasses.fields(JobConfig)}


def load_config(data: Mapping[str, Any]) -> JobConfig:
    """Build a JobConfig from a dict in any supported version."""
    current = dict(data)                      # the caller's dict is never modified
    version = current.pop("version", 1)
    if version not in MIGRATIONS and version != CURRENT_VERSION:
        raise ValueError(f"unsupported config version: {version!r}")
    while version != CURRENT_VERSION:         # one step at a time: 1 -> 2 -> 3
        current = MIGRATIONS[version](current)
        version += 1
    unknown = sorted(set(current) - FIELDS)
    if unknown:
        raise ValueError(f"unknown settings: {unknown}")
    return JobConfig(**current)


def dump_config(config: JobConfig) -> dict[str, Any]:
    """A JSON-ready dict in the current version."""
    data = dataclasses.asdict(config)
    data["sources"] = list(config.sources)    # equal to what json.loads returns
    return {"version": CURRENT_VERSION, **data}
# [end:core]
