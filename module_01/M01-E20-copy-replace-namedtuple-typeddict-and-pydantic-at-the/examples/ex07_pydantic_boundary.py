"""Pydantic validates and converts untrusted input at the boundary."""

from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator


class OrderIn(BaseModel):
    """An order as received from an external system."""

    model_config = ConfigDict(extra="forbid")        # unknown keys are errors

    order_id: str = Field(min_length=1)
    amount: Decimal = Field(gt=0)
    currency: str = "EUR"

    @field_validator("currency")
    @classmethod
    def normalize_currency(cls, value: str) -> str:
        code = value.strip().upper()
        if len(code) != 3 or not code.isalpha():
            raise ValueError("currency must be a 3-letter code")
        return code


order = OrderIn.model_validate({"order_id": "o1", "amount": "12.50", "currency": "eur"})
print(order)              # -> order_id='o1' amount=Decimal('12.50') currency='EUR'
print(order.model_dump(mode="json"))  # -> {'order_id': 'o1', 'amount': '12.50', 'currency': 'EUR'}

try:
    OrderIn.model_validate({"order_id": "", "amount": "-3", "curency": "usd"})
except ValidationError as error:
    found = [(problem["loc"][0], problem["type"]) for problem in error.errors()]
    print(found)  # -> [('order_id', 'string_too_short'), ('amount', 'greater_than'), ('curency', 'extra_forbidden')]
