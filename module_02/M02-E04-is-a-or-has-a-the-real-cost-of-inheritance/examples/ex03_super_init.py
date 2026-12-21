"""A subclass __init__ must call super().__init__, or the base's attributes never exist."""


class ApiReader:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url
        self.requests_made = 0

    def describe(self) -> str:
        return f"{self.base_url} ({self.requests_made} requests)"


class ForgetfulPagedReader(ApiReader):
    def __init__(self, base_url: str, page_size: int) -> None:
        self.page_size = page_size           # super().__init__ is never called


class PagedReader(ApiReader):
    def __init__(self, base_url: str, page_size: int) -> None:
        super().__init__(base_url)           # the base sets up its own state
        self.page_size = page_size           # then the subclass adds its own


try:
    ForgetfulPagedReader("https://api.example.com/orders", 100).describe()
except AttributeError as error:
    print(error)       # -> 'ForgetfulPagedReader' object has no attribute 'base_url'
print(PagedReader("/orders", 100).describe())    # -> /orders (0 requests)
