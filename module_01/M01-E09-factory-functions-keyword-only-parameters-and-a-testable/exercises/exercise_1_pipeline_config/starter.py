"""PipelineConfig.from_dict / from_env (STARTER - contains bugs).

A ``PipelineConfig`` holds the settings of one ``ingest`` run. Teams build it
from a JSON file (a dict) or from environment variables. The current
constructors accept typos silently, mis-read booleans and break subclasses.
"""

from collections.abc import Mapping
from typing import Any

FORMATS = ("parquet", "csv")


class PipelineConfig:
    """Validated settings of one ingest run."""

    def __init__(self, source: str, batch_size: int = 500, max_retries: int = 3,
                 dry_run: bool = False, output_format: str = "parquet") -> None:
        self.source = source
        self.batch_size = batch_size
        self.max_retries = max_retries
        self.dry_run = dry_run
        self.output_format = output_format

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> PipelineConfig:
        """Build a config from a dict, e.g. loaded from JSON."""
        return PipelineConfig(**data)

    @classmethod
    def from_json(cls, text: str) -> PipelineConfig:
        """Build a config from a JSON object such as '{"source": "x"}'."""
        raise NotImplementedError

    @classmethod
    def from_env(cls, environ: Mapping[str, str],
                 prefix: str = "INGEST_") -> PipelineConfig:
        """Build a config from variables such as INGEST_SOURCE."""
        return PipelineConfig(
            source=environ[prefix + "SOURCE"],
            batch_size=environ.get(prefix + "BATCH_SIZE", 500),
            dry_run=bool(environ.get(prefix + "DRY_RUN", False)),
        )
