"""A provider config that never prints its API key (reference solution)."""

import math
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Self

API_KEY_VARIABLE = "MINI_AGENT_API_KEY"


class ConfigError(ValueError):
    """Invalid configuration; `problems` lists everything that was found (given)."""

    def __init__(self, *problems: str) -> None:
        super().__init__("; ".join(problems))
        self.problems = problems


# [start:secret]
class Secret:
    """A value that never shows itself by accident; reveal() is the way out."""

    __slots__ = ("_value",)
    _value: str

    def __init__(self, value: str) -> None:
        if not value:
            raise ValueError("a secret cannot be empty")
        object.__setattr__(self, "_value", value)   # the only write

    def __setattr__(self, name: str, value: object) -> None:
        raise AttributeError("Secret is immutable")   # the hash must not change

    def __delattr__(self, name: str) -> None:
        raise AttributeError("Secret is immutable")

    def __reduce__(self) -> tuple[type[Secret], tuple[str]]:
        return Secret, (self._value,)     # copy, asdict() and pickle use __init__

    def reveal(self) -> str:
        return self._value

    def __repr__(self) -> str:
        return "Secret('***')"

    def __str__(self) -> str:
        return "***"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Secret) and other._value == self._value

    def __hash__(self) -> int:
        return hash(self._value)
# [end:secret]


# [start:config]
@dataclass(frozen=True, slots=True, kw_only=True)
class ProviderConfig:
    base_url: str
    model: str
    timeout_s: float = 30.0
    api_key: Secret

    @classmethod
    def from_sources(cls, section: Mapping[str, object],
                     environ: Mapping[str, str]) -> Self:
        """The [provider] section of the file, plus the key from the environment."""
        problems: list[str] = []
        if "api_key" in section:               # never repeat the value itself
            problems.append(f"provider.api_key must not be in the configuration "
                            f"file: set {API_KEY_VARIABLE} instead")
        key = environ.get(API_KEY_VARIABLE, "")
        if not key:
            problems.append(f"{API_KEY_VARIABLE} is not set")
        base_url, model = section.get("base_url"), section.get("model")
        for name, value in (("base_url", base_url), ("model", model)):
            if not isinstance(value, str) or not value:
                problems.append(f"provider.{name} is required")
        timeout = section.get("timeout_s", 30.0)
        if isinstance(timeout, bool) or not isinstance(timeout, int | float) \
                or not math.isfinite(timeout) or timeout <= 0:   # nan, inf
            problems.append("provider.timeout_s must be a positive number")
        if problems:
            raise ConfigError(*problems)
        assert isinstance(base_url, str) and isinstance(model, str)
        assert isinstance(timeout, int | float)
        return cls(base_url=base_url, model=model, timeout_s=float(timeout),
                   api_key=Secret(key))

    def to_log_dict(self) -> dict[str, object]:
        """The settings as they may appear in a log."""
        return {"base_url": self.base_url, "model": self.model,
                "timeout_s": self.timeout_s, "api_key": str(self.api_key)}
# [end:config]
