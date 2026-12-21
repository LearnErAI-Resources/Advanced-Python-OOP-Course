"""The same capability without a mixin: a class decorator, then a function."""

import json
from dataclasses import asdict, dataclass


@dataclass
class Customer:                       # @dataclass writes __init__ and __repr__
    customer_id: int
    email: str


def to_json(record: Customer) -> str:
    """A plain function: no base class, nothing to inherit."""
    return json.dumps(asdict(record), sort_keys=True)


ada = Customer(7, "ada@example.com")
print(ada)              # -> Customer(customer_id=7, email='ada@example.com')
print(to_json(ada))     # -> {"customer_id": 7, "email": "ada@example.com"}
