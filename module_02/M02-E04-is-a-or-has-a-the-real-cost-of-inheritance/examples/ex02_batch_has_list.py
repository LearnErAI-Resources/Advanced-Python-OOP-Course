"""The same batch by composition: it has a list and exposes only what it promises."""

from collections.abc import Iterator


class OrderBatch:
    """Orders waiting to be written; every order must have an "id"."""

    def __init__(self) -> None:
        self._orders: list[dict[str, object]] = []   # has-a: an internal list

    def add(self, order: dict[str, object]) -> None:
        if "id" not in order:
            raise ValueError("an order needs an id")
        self._orders.append(order)

    def __len__(self) -> int:
        return len(self._orders)                     # forwarded to the list

    def __iter__(self) -> Iterator[dict[str, object]]:
        return iter(self._orders)                    # forwarded to the list


batch = OrderBatch()
batch.add({"id": 1, "amount": 12.5})
print(len(batch), [order["id"] for order in batch])  # -> 1 [1]
print(hasattr(batch, "insert"), isinstance(batch, list))  # -> False False
