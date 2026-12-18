"""Load old and new file formats into one model; reject what you do not know."""

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, ValidationError, model_validator


class ExportSettings(BaseModel):
    """Current format: version 2."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    version: Literal[2]                          # required: missing means v1
    output_dir: str
    compression: Literal["none", "gzip", "zstd"] = "none"

    @model_validator(mode="before")
    @classmethod
    def upgrade_v1(cls, data: Any) -> Any:
        """Version 1 used "out" and a boolean "gzip" flag."""
        if not isinstance(data, dict) or data.get("version", 1) != 1:
            return data
        old = dict(data)                           # never edit the caller's dict
        for old_key, new_key in (("out", "output_dir"), ("gzip", "compression")):
            if old_key in old and new_key in old:  # never pick one value silently
                raise ValueError(f"conflicting keys: {old_key!r} and {new_key!r}")
        new: dict[str, Any] = {"version": 2}
        if "output_dir" not in old:                # a new name given alone is kept
            new["output_dir"] = old.pop("out", None)
        if "compression" not in old:
            new["compression"] = "gzip" if old.pop("gzip", False) else "none"
        old.pop("version", None)
        return {**old, **new}                      # leftovers still meet "forbid"


v1 = '{"version": 1, "out": "/data/exports", "gzip": true}'
v2 = '{"version": 2, "output_dir": "/data/exports", "compression": "zstd"}'
print(ExportSettings.model_validate_json(v1))  # -> version=2 output_dir='/data/exports' compression='gzip'
print(ExportSettings.model_validate_json(v2).compression)    # -> zstd
upgraded = ExportSettings.model_validate_json(v1).model_dump_json()
print(upgraded)  # -> {"version":2,"output_dir":"/data/exports","compression":"gzip"}

try:
    ExportSettings.model_validate_json('{"version": 2, "output_dir": "x", "level": 9}')
except ValidationError as error:
    print(error.errors()[0]["type"], error.errors()[0]["loc"])  # -> extra_forbidden ('level',)
