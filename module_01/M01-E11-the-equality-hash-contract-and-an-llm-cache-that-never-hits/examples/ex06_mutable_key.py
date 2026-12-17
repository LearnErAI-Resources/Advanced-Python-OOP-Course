"""A key whose hashed fields change after insertion is lost in its set or dict."""


class CustomerKey:
    def __init__(self, customer_id: int) -> None:
        self.customer_id = customer_id

    def __repr__(self) -> str:
        return f"CustomerKey({self.customer_id})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CustomerKey):
            return NotImplemented
        return self.customer_id == other.customer_id

    def __hash__(self) -> int:
        return hash(self.customer_id)


key = CustomerKey(17)
churned = {key}
key.customer_id = 42                      # mutates a field used by the hash

print(churned)                            # -> {CustomerKey(42)}
print(key in churned)                     # -> False
print(CustomerKey(17) in churned)         # -> False
print(CustomerKey(42) in churned)         # -> False
