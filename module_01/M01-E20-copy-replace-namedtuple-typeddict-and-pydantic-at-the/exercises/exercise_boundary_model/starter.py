"""OrderRecord dataclass vs Pydantic OrderIn (STARTER - contains bugs).

Orders arrive in ``ingest`` as JSON from several shops. ``OrderIn`` validates
that untrusted input at the boundary; ``OrderRecord`` is the domain object the
pipeline passes around. Today the record can be modified anywhere, invalid
values get in, and typos in keys are silently accepted.
"""

from dataclasses import dataclass
from decimal import Decimal

from pydantic import BaseModel


@dataclass
class OrderRecord:
    """A validated order inside the pipeline."""

    order_id: str
    customer_id: str
    amount: Decimal
    currency: str
    items: list[str]


class OrderIn(BaseModel):
    """An order as received from a shop."""

    order_id: str
    customer_id: str
    amount: Decimal
    currency: str = "EUR"
    items: list[str] = []

    def to_record(self) -> OrderRecord:
        raise NotImplementedError
