"""The same diamond, written cooperatively: super() and keyword arguments."""

# [start:base]
from typing import Any, override


class ApiReader:
    """Reads one API path; the network is simulated in memory."""

    sessions_opened = 0                          # stands for real connections

    def __init__(self, *, base_url: str) -> None:   # root: ends the chain
        ApiReader.sessions_opened += 1
        self.base_url = base_url
        self.requests_made = 0
        self.failures_left = 0                   # next requests that will fail

    def read(self, path: str) -> list[str]:
        self.requests_made += 1
        if self.failures_left > 0:
            self.failures_left -= 1
            raise ConnectionError(f"{self.base_url}{path} timed out")
        return [f"{path}:1", f"{path}:2"]
# [end:base]


# [start:readers]
class RetryingReader(ApiReader):
    def __init__(self, *, max_retries: int = 3, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.max_retries = max_retries

    @override
    def read(self, path: str) -> list[str]:
        attempts_left = self.max_retries
        while True:
            try:
                return super().read(path)        # next in the MRO, maybe the cache
            except ConnectionError:
                attempts_left -= 1
                if attempts_left == 0:
                    raise


class CachingReader(ApiReader):
    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.cache: dict[str, list[str]] = {}

    @override
    def read(self, path: str) -> list[str]:
        if path not in self.cache:
            self.cache[path] = super().read(path)
        return self.cache[path]


class CachedRetryingReader(RetryingReader, CachingReader):
    pass                                         # the MRO does the wiring
# [end:readers]


# [start:demo]
names = [cls.__name__ for cls in CachedRetryingReader.__mro__]
print(names[1:4])            # -> ['RetryingReader', 'CachingReader', 'ApiReader']
reader = CachedRetryingReader(base_url="https://api.example.com", max_retries=3)
reader.failures_left = 1
reader.read("/orders")                           # fails once, then succeeds
reader.read("/orders")                           # served from the cache
print(reader.requests_made, len(reader.cache))   # -> 2 1
print(ApiReader.sessions_opened)                 # -> 1
# [end:demo]
