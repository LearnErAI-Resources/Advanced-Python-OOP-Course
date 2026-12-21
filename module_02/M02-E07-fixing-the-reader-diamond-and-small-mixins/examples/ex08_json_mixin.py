"""A mixin: one small capability, no state, written against a stated requirement."""

import json


class JsonMixin:
    """Adds to_json(). Requires the host class to define to_dict()."""

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), sort_keys=True)  # provided by the host


class Customer(JsonMixin):
    def __init__(self, customer_id: int, email: str) -> None:
        self.customer_id = customer_id
        self.email = email

    def to_dict(self) -> dict[str, object]:
        return {"id": self.customer_id, "email": self.email}


class Order(JsonMixin):
    def __init__(self, order_id: int, amount: float) -> None:
        self.order_id = order_id
        self.amount = amount

    def to_dict(self) -> dict[str, object]:
        return {"id": self.order_id, "amount": self.amount}


print(Customer(7, "ada@example.com").to_json())  # -> {"email": "ada@example.com", "id": 7}
print(Order(42, 12.5).to_json())                 # -> {"amount": 12.5, "id": 42}
