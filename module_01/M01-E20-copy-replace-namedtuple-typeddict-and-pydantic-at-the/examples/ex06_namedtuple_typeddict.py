"""NamedTuple: a tuple with field names. TypedDict: a type for plain dicts."""

from typing import NamedTuple, NotRequired, TypedDict


class Coordinate(NamedTuple):
    lat: float
    lon: float


paris = Coordinate(48.85, 2.35)
lat, lon = paris                               # unpacks like any tuple
print(paris, paris.lat, paris[1])              # -> Coordinate(lat=48.85, lon=2.35) 48.85 2.35
print(paris == (48.85, 2.35))                  # -> True


class OrderPayload(TypedDict):
    id: str
    amount: float
    coupon: NotRequired[str]


payload: OrderPayload = {"id": "o1", "amount": 12.5}
print(type(payload).__name__, payload)         # -> dict {'id': 'o1', 'amount': 12.5}

wrong: OrderPayload = {"id": "o2", "amount": "12.5"}  # a type checker flags this
print(type(wrong["amount"]).__name__)          # -> str
