"""OrderRecord dataclass vs Pydantic OrderIn (REFERENCE SOLUTION)."""

from dataclasses import dataclass
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator


def _currency_code(value: str) -> str:
    code = value.strip().upper()
    if len(code) != 3 or not code.isalpha():
        raise ValueError(f"currency must be a 3-letter code, got {value!r}")
    return code


@dataclass(frozen=True, slots=True, kw_only=True)
class OrderRecord:
    """A validated order inside the pipeline: immutable, hashable."""

    order_id: str
    customer_id: str
    amount: Decimal
    currency: str
    items: tuple[str, ...] = ()

    def __post_init__(self) -> None:  # the domain invariant, even without OrderIn
        if self.amount <= 0:
            raise ValueError(f"amount must be > 0, got {self.amount}")
        object.__setattr__(self, "currency", _currency_code(self.currency))
        object.__setattr__(self, "items", tuple(self.items))


class OrderIn(BaseModel):
    """An order as received from a shop: untrusted, converted, checked."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    order_id: str = Field(min_length=1)
    customer_id: str = Field(min_length=1)
    amount: Decimal = Field(gt=0)
    currency: str = "EUR"
    items: list[str] = Field(default_factory=list)

    @field_validator("currency")
    @classmethod
    def _check_currency(cls, value: str) -> str:
        return _currency_code(value)

    def to_record(self) -> OrderRecord:
        """Leave the boundary: build the domain object."""
        return OrderRecord(order_id=self.order_id, customer_id=self.customer_id,
                           amount=self.amount, currency=self.currency,
                           items=tuple(self.items))
