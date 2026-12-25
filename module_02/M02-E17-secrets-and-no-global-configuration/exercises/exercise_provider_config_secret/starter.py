"""A provider config that never prints its API key (STARTER).

mini_agent's provider settings come from the [provider] section of a TOML
file, already parsed into a dict, plus the API key. Today the key is a plain
str: it appears in repr(), in f-strings, in asdict() sent to a log, and it
may even be read from the file.

Your task (this TP is independent: everything it needs is in this file):

- Secret(value): repr() is "Secret('***')", str() is "***" (so f-strings
  are masked), reveal() returns the value, == compares the values, hashable
  and immutable (assigning or deleting _value raises AttributeError); an
  empty value raises ValueError.
- ProviderConfig(*, base_url, model, timeout_s=30.0, api_key: Secret): a
  frozen, slotted, keyword-only dataclass.
- ProviderConfig.from_sources(section, environ):
  - api_key comes from environ["MINI_AGENT_API_KEY"] only;
  - an "api_key" in the file section is a problem whose message never
    contains the value;
  - a missing or empty variable is the problem "MINI_AGENT_API_KEY is not
    set";
  - base_url and model are required strings;
  - timeout_s (default 30.0) must be a finite, positive number (a bool,
    nan or inf is not accepted) and is stored as a float;
  - every problem goes into one ConfigError (given below).
- to_log_dict() returns base_url, model, timeout_s and api_key, the key as
  "***".
"""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Self


class ConfigError(ValueError):
    """Invalid configuration; `problems` lists everything that was found (given)."""

    def __init__(self, *problems: str) -> None:
        super().__init__("; ".join(problems))
        self.problems = problems


@dataclass(frozen=True)
class ProviderConfig:
    base_url: str
    model: str
    api_key: str
    timeout_s: float = 30.0

    @classmethod
    def from_sources(cls, section: Mapping[str, object],
                     environ: Mapping[str, str]) -> Self:
        key = section.get("api_key") or environ.get("MINI_AGENT_API_KEY")
        if not key:
            raise ConfigError(f"invalid api key {key!r}")
        return cls(base_url=str(section["base_url"]), model=str(section["model"]),
                   api_key=str(key), timeout_s=float(str(section.get("timeout_s", 30))))
