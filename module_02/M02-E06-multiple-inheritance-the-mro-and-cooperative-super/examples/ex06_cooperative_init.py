"""Cooperative __init__: each class takes its keywords and passes the rest on."""

from typing import Any


class Component:
    """Root of the hierarchy: ends the chain, so it does not call super()."""

    def __init__(self, *, name: str) -> None:
        self.name = name


class Retrying(Component):
    def __init__(self, *, max_retries: int = 3, **kwargs: Any) -> None:
        super().__init__(**kwargs)               # the rest goes down the MRO
        self.max_retries = max_retries


class Timed(Component):
    def __init__(self, *, timeout_s: float = 10.0, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.timeout_s = timeout_s


class ApiClient(Retrying, Timed):
    pass


client = ApiClient(name="orders-api", timeout_s=2.5)
print(vars(client))   # -> {'name': 'orders-api', 'timeout_s': 2.5, 'max_retries': 3}
try:
    ApiClient(name="orders-api", colour="red")
except TypeError as error:
    print(error)      # -> Component.__init__() got an unexpected keyword argument 'colour'
