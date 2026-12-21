"""An order batch that inherits from list: every list method bypasses its rule (anti-pattern)."""


class OrderBatch(list[dict[str, object]]):
    """Orders waiting to be written; every order must have an "id"."""

    def append(self, order: dict[str, object]) -> None:
        if "id" not in order:
            raise ValueError("an order needs an id")
        super().append(order)


batch = OrderBatch()
batch.append({"id": 1, "amount": 12.5})
batch.insert(0, {"amount": 3.0})         # inherited: no check
batch.extend([{"amount": 7.0}])          # inherited: no check
batch += [{"amount": 1.0}]               # inherited: no check
print(len(batch), sum("id" in order for order in batch))  # -> 4 1
print(len([name for name in dir(list) if not name.startswith("_")]))  # -> 11
