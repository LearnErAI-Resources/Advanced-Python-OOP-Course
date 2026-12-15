"""Per-instance vs shared settings (STARTER - incomplete).

``PipelineSettings`` holds the settings of one pipeline run. Defaults live on
the class and are shared; each run may override some of them.
"""

from typing import Any


class PipelineSettings:
    """Settings of one pipeline run: class-level defaults, per-run overrides."""

    SETTING_NAMES = ("batch_size", "max_retries", "output_format")
    batch_size = 500
    max_retries = 3
    output_format = "parquet"

    def __init__(self, **overrides: Any) -> None:
        for name, value in overrides.items():
            setattr(self, name, value)

    def is_overridden(self, name: str) -> bool:
        """True if this run has its own value for ``name``."""
        return getattr(self, name) != getattr(PipelineSettings, name)

    def effective(self) -> dict[str, Any]:
        """Return every setting with the value that applies to this run."""
        raise NotImplementedError

    def reset(self, name: str) -> None:
        """Drop this run's override so the class default applies again."""
        raise NotImplementedError
