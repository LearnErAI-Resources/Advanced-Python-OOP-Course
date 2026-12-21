"""Video-only example (M02-E06 pause and predict): Validate's super() inside a Clean."""

from typing import Any


class Step:
    def __init__(self, *, name: str) -> None:
        self.name = name


class Validate(Step):
    def __init__(self, *, rules: list[str], **kwargs: Any) -> None:
        super().__init__(**kwargs)               # which __init__ runs next?
        self.rules = rules


class Deduplicate(Step):
    def __init__(self, *, key: str, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.key = key


class Clean(Validate, Deduplicate):
    pass


clean = Clean(name="orders", rules=["id is required"], key="email")
print(vars(clean))   # -> {'name': 'orders', 'key': 'email', 'rules': ['id is required']}
try:
    Validate(name="orders", rules=["id is required"], key="email")
except TypeError as error:
    print(error)     # -> Step.__init__() got an unexpected keyword argument 'key'
