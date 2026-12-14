"""Every object has an identity, a type and a value."""

scores = [0.91, 0.87]
print(type(scores).__name__)      # -> list
print(scores)                     # -> [0.91, 0.87]

latest = scores                   # a second name, not a second list
print(id(latest) == id(scores))   # -> True

scores.append(0.95)               # the value changes in place...
print(latest)                     # -> [0.91, 0.87, 0.95]
# ...but the identity does not:
print(id(latest) == id(scores))   # -> True
