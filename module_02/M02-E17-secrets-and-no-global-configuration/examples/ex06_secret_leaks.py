"""Four ways a plain-string API key escapes (anti-pattern)."""

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class WarehouseConfig:
    """Anti-pattern: the key is an ordinary str."""

    url: str
    api_key: str


def check_key(key: str) -> None:
    if not key.startswith("wh-live-"):
        raise ValueError(f"invalid warehouse key {key!r}")    # echoes the input


config = WarehouseConfig(url="https://warehouse.example.com/upload", api_key="wh-7Hq2")
print(config)           # -> WarehouseConfig(url='https://warehouse.example.com/upload', api_key='wh-7Hq2')
print(f"uploading with {config.api_key}")      # -> uploading with wh-7Hq2
print(asdict(config)["api_key"])               # -> wh-7Hq2
try:
    check_key(config.api_key)
except ValueError as error:
    print(error)                               # -> invalid warehouse key 'wh-7Hq2'
