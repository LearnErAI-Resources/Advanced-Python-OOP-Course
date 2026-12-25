"""The same four leaks with Secret; field(repr=False) protects only repr."""

from dataclasses import asdict, dataclass, field

from ingest_config import Secret, WarehouseConfig

config = WarehouseConfig(api_key=Secret("wh-7Hq2"))
print(config)           # -> WarehouseConfig(url='https://warehouse.example.com/upload', api_key=Secret('***'))
print(f"uploading with {config.api_key}")      # -> uploading with ***
print(repr(asdict(config)["api_key"]))         # -> Secret('***')
headers = {"Authorization": f"Bearer {config.api_key.reveal()}"}   # the one place
print(headers["Authorization"] == "Bearer wh-7Hq2")                # -> True


@dataclass(frozen=True)
class HalfHidden:
    url: str
    api_key: str = field(repr=False)


half = HalfHidden("https://warehouse.example.com/upload", "wh-7Hq2")
print(half)                    # -> HalfHidden(url='https://warehouse.example.com/upload')
print(f"uploading with {half.api_key}")        # -> uploading with wh-7Hq2
print(asdict(half)["api_key"])                 # -> wh-7Hq2
