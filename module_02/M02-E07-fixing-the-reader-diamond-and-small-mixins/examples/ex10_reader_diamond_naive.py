"""A reader diamond where every class calls its parent by name (anti-pattern)."""


class ApiReader:
    """Reads one API path; the network is simulated in memory."""

    sessions_opened = 0                          # stands for real connections

    def __init__(self, base_url: str) -> None:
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


class RetryingReader(ApiReader):
    def __init__(self, base_url: str, max_retries: int) -> None:
        ApiReader.__init__(self, base_url)
        self.max_retries = max_retries

    def read(self, path: str) -> list[str]:
        attempts_left = self.max_retries
        while True:
            try:
                return ApiReader.read(self, path)     # skips any cache
            except ConnectionError:
                attempts_left -= 1
                if attempts_left == 0:
                    raise


class CachingReader(ApiReader):
    def __init__(self, base_url: str) -> None:
        ApiReader.__init__(self, base_url)
        self.cache: dict[str, list[str]] = {}

    def read(self, path: str) -> list[str]:
        if path not in self.cache:
            self.cache[path] = ApiReader.read(self, path)
        return self.cache[path]


class CachedRetryingReader(RetryingReader, CachingReader):
    def __init__(self, base_url: str, max_retries: int) -> None:
        RetryingReader.__init__(self, base_url, max_retries)
        CachingReader.__init__(self, base_url)    # ApiReader.__init__ again


reader = CachedRetryingReader("https://api.example.com", max_retries=3)
reader.failures_left = 1
reader.read("/orders")
reader.read("/orders")
print(reader.requests_made, len(reader.cache))   # -> 3 0
print(ApiReader.sessions_opened)                 # -> 2
