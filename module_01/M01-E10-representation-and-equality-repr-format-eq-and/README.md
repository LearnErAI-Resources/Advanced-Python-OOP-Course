# M01-E10 — Representation and equality: __repr__, __format__, __eq__ and NotImplemented

Companion files for the episode *Representation and Equality: `__repr__`, `__format__`,
`__eq__` and `NotImplemented`*. They are the four example scripts shown on screen, so you can
run them, change a line and predict the result before you run it again.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_repr_str.py` | `__repr__` for developers and `__str__` for users; f-strings with `!r` and lists use the repr. |
| `examples/ex02_format.py` | `__format__` reads the text after the colon: an `ms` suffix of its own, the rest delegated to `float`. |
| `examples/ex03_eq_notimplemented.py` | `__eq__` returns `NotImplemented` for unknown types; returning `False` instead makes equality depend on the order. |
| `examples/ex04_notimplemented_in_bool.py` | A hand-written `__ne__` that uses `NotImplemented` as a boolean raises `TypeError`. |

## Requirements

Python 3.14. The scripts use only the standard library. `ex04_notimplemented_in_bool.py` shows
the Python 3.14 behavior: earlier versions treat `NotImplemented` as true, so the result is
different there.

## How to follow along

Run a script from the `examples` folder, for example `python ex03_eq_notimplemented.py`. A
comment such as `# -> True` shows what the line prints.

`BadSku` in `ex03_eq_notimplemented.py` and the `__ne__` method in
`ex04_notimplemented_in_bool.py` are marked as anti-patterns: they show the mistake, not code
to copy.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. A class `Report` defines only `__repr__`, which returns `"Report(3)"`. What does
   `print(Report())` show?
2. The `__eq__` method of `Sku` returns `False` when the other operand is not a `Sku`. What
   breaks?

Answers:

1. `Report(3)`. `print` calls `str`, and `str` falls back to `__repr__`.
2. Symmetry. The other operand never gets a chance to answer, so `a == b` and `b == a` can
   disagree. Return `NotImplemented` instead.
