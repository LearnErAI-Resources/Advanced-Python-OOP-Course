"""`==` compares values, `is` compares identities."""

batch_a = [{"id": 1}, {"id": 2}]
batch_b = [{"id": 1}, {"id": 2}]  # same value, built separately

print(batch_a == batch_b)        # -> True
print(batch_a is batch_b)        # -> False

batch_c = batch_a                # one object, two names
print(batch_c is batch_a)        # -> True

config: dict[str, str] | None = None
print(config is None)            # -> True
