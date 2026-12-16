"""PipelineConfig.from_dict / from_env (REFERENCE SOLUTION)."""

import json
from collections.abc import Callable, Mapping
from typing import Any, Self

FORMATS = ("parquet", "csv")
FIELDS = ("source", "batch_size", "max_retries", "dry_run", "output_format")
_BOOLEANS = {"1": True, "true": True, "yes": True, "on": True,
             "0": False, "false": False, "no": False, "off": False}


def parse_bool(text: str) -> bool:
    """Read a boolean written as text: true/false, yes/no, on/off, 1/0."""
    value = _BOOLEANS.get(text.strip().lower())
    if value is None:
        raise ValueError(f"not a boolean: {text!r}")
    return value


class PipelineConfig:
    """Validated settings of one ingest run."""

    def __init__(self, *, source: str, batch_size: int = 500, max_retries: int = 3,
                 dry_run: bool = False, output_format: str = "parquet") -> None:
        if not source:
            raise ValueError("source is empty")
        if batch_size <= 0:
            raise ValueError(f"batch_size must be > 0, got {batch_size}")
        if max_retries < 0:
            raise ValueError(f"max_retries must be >= 0, got {max_retries}")
        if output_format not in FORMATS:
            raise ValueError(f"output_format must be one of {FORMATS}")
        self.source, self.batch_size, self.max_retries = source, batch_size, max_retries
        self.dry_run, self.output_format = dry_run, output_format

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Self:
        """Build a config from a dict, e.g. loaded from JSON."""
        unknown = sorted(set(data) - set(FIELDS))
        if unknown:
            raise ValueError(f"unknown settings: {unknown}")
        return cls(**data)  # missing "source" -> TypeError from __init__

    @classmethod
    def from_json(cls, text: str) -> Self:
        """Build a config from a JSON object such as '{"source": "x"}'."""
        return cls.from_dict(json.loads(text))  # cls: subclasses still work

    @classmethod
    def from_env(cls, environ: Mapping[str, str], *, prefix: str = "INGEST_") -> Self:
        """Build a config from variables such as INGEST_SOURCE."""
        if prefix + "SOURCE" not in environ:
            raise ValueError(f"missing {prefix}SOURCE")
        values: dict[str, Any] = {"source": environ[prefix + "SOURCE"]}
        converters: dict[str, Callable[[str], Any]] = {
            "BATCH_SIZE": int, "MAX_RETRIES": int,
            "DRY_RUN": parse_bool, "OUTPUT_FORMAT": str}
        for suffix, convert in converters.items():
            if prefix + suffix in environ:  # other variables are ignored
                values[suffix.lower()] = convert(environ[prefix + suffix])
        return cls(**values)
