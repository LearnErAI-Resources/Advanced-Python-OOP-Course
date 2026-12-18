"""Stopping early is not closing: the code that starts a generator closes it."""

from collections.abc import Iterator
from itertools import islice

events: list[str] = []


def read_orders(source: str) -> Iterator[str]:
    events.append(f"open {source}")             # stands in for opening a file
    try:
        for number in range(1, 100_001):
            yield f"{source}-{number}"
    finally:
        events.append(f"close {source}")


orders = read_orders("a")
print(list(islice(orders, 2)))       # -> ['a-1', 'a-2']
print(events)                        # -> ['open a']
orders.close()
print(events)                        # -> ['open a', 'close a']

orders = read_orders("b")
try:
    for order in orders:
        raise ValueError(f"cannot load {order}")
except ValueError as error:
    print(error)                     # -> cannot load b-1
finally:
    orders.close()
print(events[2:])                    # -> ['open b', 'close b']
