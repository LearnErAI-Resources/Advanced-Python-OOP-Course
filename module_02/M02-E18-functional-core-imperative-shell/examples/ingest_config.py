"""The nightly export's configuration: Secret, sections, ConfigError and the loader.

It was shown on screen in earlier episodes; ex12 imports it.
"""

import tomllib
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any


# [start:secret]
class Secret:
    """A value that never shows itself by accident."""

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
        """The one explicit way to read the value."""
        return self._value

    def __repr__(self) -> str:
        return "Secret('***')"

    def __str__(self) -> str:
        return "***"                           # f-strings use str() too

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Secret) and other._value == self._value

    def __hash__(self) -> int:
        return hash(self._value)
# [end:secret]


# [start:sections]
@dataclass(frozen=True, slots=True, kw_only=True)
class SourceConfig:
    path: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ExportConfig:
    min_amount: float = 0.0
    dry_run: bool = False
    output: str = "orders.jsonl"


@dataclass(frozen=True, slots=True, kw_only=True)
class WarehouseConfig:
    url: str = "https://warehouse.example.com/upload"
    api_key: Secret


@dataclass(frozen=True, slots=True, kw_only=True)
class AppConfig:
    source: SourceConfig
    export: ExportConfig
    warehouse: WarehouseConfig
# [end:sections]


# [start:error]
class ConfigError(ValueError):
    """Invalid configuration; `problems` lists everything that was found."""

    def __init__(self, *problems: str) -> None:
        super().__init__("; ".join(problems))
        self.problems = problems
# [end:error]


def parse_bool(text: str) -> bool:
    """The boolean converter: "true", "yes", "1" or "on", and their opposites."""
    match text.strip().lower():
        case "1" | "true" | "yes" | "on":
            return True
        case "0" | "false" | "no" | "off":
            return False
    raise ValueError(f"not a boolean: {text!r}")


Layer = dict[str, dict[str, Any]]

DEFAULTS: Layer = {
    "export": {"min_amount": 0.0, "dry_run": False, "output": "orders.jsonl"},
    "warehouse": {"url": "https://warehouse.example.com/upload"},
}
FILE_FIELDS: dict[str, dict[str, type]] = {
    "source": {"path": str},
    "export": {"min_amount": float, "dry_run": bool, "output": str},
    "warehouse": {"url": str},
}

# [start:env_table]
PREFIX = "INGEST_"
ENV_VARS: dict[str, tuple[str, str, Callable[[str], Any]]] = {
    "INGEST_SOURCE_PATH": ("source", "path", str),
    "INGEST_MIN_AMOUNT": ("export", "min_amount", float),
    "INGEST_DRY_RUN": ("export", "dry_run", parse_bool),
    "INGEST_WAREHOUSE_KEY": ("warehouse", "api_key", Secret),
}
# [end:env_table]


# [start:read_env]
def read_environment(environ: Mapping[str, str], problems: list[str]) -> Layer:
    """The application's variables only: a typo in our namespace is a problem."""
    layer: Layer = {}
    for name, text in environ.items():
        if not name.startswith(PREFIX):
            continue                               # PATH, HOME...: not ours
        if name not in ENV_VARS:
            problems.append(f"environment {name}: unknown variable")
            continue
        section, key, convert = ENV_VARS[name]
        try:
            layer.setdefault(section, {})[key] = convert(text)
        except ValueError as error:
            problems.append(f"environment {name}: {error}")
    return layer
# [end:read_env]


def has_type(value: object, expected: type) -> bool:
    """TOML gives typed values; an int is accepted where a float is expected."""
    if isinstance(value, bool):
        return expected is bool
    if expected is float:
        return isinstance(value, int | float)
    return isinstance(value, expected)


def read_file(data: Mapping[str, Any], problems: list[str]) -> Layer:
    """The TOML layer: known sections and keys, with the right types, and no secrets."""
    layer: Layer = {}
    for section, values in data.items():
        if section not in FILE_FIELDS or not isinstance(values, dict):
            problems.append(f"config file [{section}]: unknown section")
            continue
        for key, value in values.items():
            where = f"config file {section}.{key}"
            expected = FILE_FIELDS[section].get(key)
            if key == "api_key":
                problems.append(f"{where}: secrets must come from INGEST_WAREHOUSE_KEY")
            elif expected is None:
                problems.append(f"{where}: unknown key")
            elif not has_type(value, expected):
                problems.append(f"{where}: expected {expected.__name__}")
            else:
                layer.setdefault(section, {})[key] = expected(value)
    return layer


def merge(*layers: Layer) -> Layer:
    """Key by key, lowest priority first: a layer overrides only what it supplies."""
    merged: Layer = {}
    for layer in layers:
        for section, values in layer.items():
            merged.setdefault(section, {}).update(values)
    return merged


# [start:load]
def load_app_config(toml_text: str, environ: Mapping[str, str],
                cli: Layer | None = None) -> AppConfig:
    """Defaults < TOML < environment < CLI, checked completely, built once."""
    try:
        data = tomllib.loads(toml_text)
    except tomllib.TOMLDecodeError as error:       # no values: nothing else to check
        raise ConfigError(f"config file line {error.lineno}, column {error.colno}: "
                          f"{error.msg}") from error
    problems: list[str] = []
    merged = merge(DEFAULTS, read_file(data, problems),
                   read_environment(environ, problems), cli or {})
    if "path" not in merged.get("source", {}):
        problems.append("source.path is required (config file or INGEST_SOURCE_PATH)")
    if "api_key" not in merged["warehouse"] and "INGEST_WAREHOUSE_KEY" not in environ:
        problems.append("INGEST_WAREHOUSE_KEY is not set")
    if problems:
        raise ConfigError(*problems)               # every semantic problem at once
    return AppConfig(source=SourceConfig(**merged["source"]),
                     export=ExportConfig(**merged["export"]),
                     warehouse=WarehouseConfig(**merged["warehouse"]))
# [end:load]
