"""Per-instance vs shared settings (REFERENCE SOLUTION)."""

from typing import Any


class PipelineSettings:
    """Settings of one pipeline run: class-level defaults, per-run overrides."""

    SETTING_NAMES = ("batch_size", "max_retries", "output_format")
    batch_size = 500           # defaults: immutable values, shared by all runs
    max_retries = 3
    output_format = "parquet"

    def __init__(self, **overrides: Any) -> None:
        for name, value in overrides.items():
            if name not in self.SETTING_NAMES:
                raise ValueError(f"unknown setting: {name!r}")
            setattr(self, name, value)  # an entry in this instance's __dict__

    def is_overridden(self, name: str) -> bool:
        """True if this run has its own value for ``name``."""
        return name in vars(self)  # where the value lives, not what it is

    def effective(self) -> dict[str, Any]:
        """Return every setting with the value that applies to this run."""
        return {name: getattr(self, name) for name in self.SETTING_NAMES}

    def reset(self, name: str) -> None:
        """Drop this run's override so the class default applies again."""
        vars(self).pop(name, None)  # no error if there was no override
