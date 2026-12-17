"""Inherit from collections.abc.Mapping: write 3 methods, get the rest for free."""

from collections.abc import Iterator, Mapping


class Headers(Mapping[str, str]):
    """Read-only HTTP headers whose keys ignore case."""

    def __init__(self, items: Mapping[str, str]) -> None:
        self._items = {key.lower(): value for key, value in items.items()}

    def __getitem__(self, key: str) -> str:
        return self._items[key.lower()]

    def __iter__(self) -> Iterator[str]:
        return iter(self._items)

    def __len__(self) -> int:
        return len(self._items)


headers = Headers({"Content-Type": "application/json", "X-Request-Id": "r-1"})
print(headers["content-type"])           # -> application/json
print("X-REQUEST-ID" in headers)         # -> True
print(headers.get("Accept", "*/*"))      # -> */*
print(dict(headers.items()))  # -> {'content-type': 'application/json', 'x-request-id': 'r-1'}
print(isinstance(headers, Mapping))      # -> True
try:
    headers["Accept"] = "text/html"      # no __setitem__: read-only
except TypeError as error:
    print(error)               # -> 'Headers' object does not support item assignment
