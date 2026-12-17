# M01-E13 — Reflected and in-place operators: sum(), subclasses and +=

Companion files for the episode *Reflected and In-Place Operators: `sum()`, Subclasses and `+=`*.
They are the three example scripts shown on screen, so you can run them, change a line and
predict the result before you run it again.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex02_radd_and_subclasses.py` | `__radd__` lets `sum()` start from `0`; a typed start value works too; `type(self)(...)` keeps the subclass. |
| `examples/ex03_builtin_subclass.py` | Arithmetic on a `float` subclass returns a `float`, unless the subclass redefines the operator. |
| `examples/ex04_iadd.py` | `+=` modifies a mutable object through `__iadd__`, and rebinds the name of an immutable one through `__add__`. |

## Requirements

Python 3.14. The scripts use only the standard library. Several classes name themselves in an
annotation inside the class body, which works without quotes since Python 3.14.

## How to follow along

Run a script from the `examples` folder, for example `python ex04_iadd.py`. A comment such as
`# -> Share` shows what the line prints.

Two changes to try, after predicting the result:

- In `ex02_radd_and_subclasses.py`, remove the `__radd__` method: `sum(costs)` raises
  `TypeError`.
- In `ex04_iadd.py`, remove `return self` from `__iadd__`: after `basket += "apple"`, `basket` is
  `None`.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. In `x + y`, when is `y.__radd__` called?
2. This `__iadd__` has no return statement. What is `x` after `x += y`?

   ```python
   def __iadd__(self, other):
       self.items.append(other)
   ```

Answers:

1. When the operand types differ and `x.__add__` is missing or returns `NotImplemented`. One
   exception: if the type of `y` is a subclass of the type of `x` that overrides `__radd__`,
   Python asks `y.__radd__` first.
2. `None`. The item was appended, but Python binds the return value of `__iadd__` to `x`, and a
   function without a return statement returns `None`.
