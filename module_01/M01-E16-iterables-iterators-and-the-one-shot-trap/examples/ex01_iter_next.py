"""A for loop is iter() once, then next() until StopIteration."""

order_ids = ["o1", "o2"]
iterator = iter(order_ids)          # what `for` does first

print(next(iterator), next(iterator))   # -> o1 o2
try:
    next(iterator)
except StopIteration:
    print("exhausted")                  # -> exhausted
print(next(iterator, "no more"))        # -> no more

# An iterator is its own iterable; a list hands out a new iterator each time.
print(iter(iterator) is iterator)       # -> True
print(iter(order_ids) is iter(order_ids))  # -> False
