# M01-E14 — Container protocols, truthiness and collections.abc

Companion files for the episode *Container Protocols, Truthiness and `collections.abc`*: the three
example scripts shown on screen, the exercise with the code to start from, and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex05_sequence_protocol.py` | `__len__` and `__getitem__` give `len()`, indexing, slices that keep the type, iteration and `in`. |
| `examples/ex06_falsy_trap.py` | A container with `__len__` is false when empty: `if not batch` skips a real, empty batch. |
| `examples/ex07_mapping_abc.py` | Read-only HTTP headers built on `collections.abc.Mapping`: three methods written, the rest inherited. |
| `exercises/exercise_schema/starter.py` | The code the exercise starts from. |
| `solutions/exercise_schema/solution.py` | The correction shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library. `Tokens` in `ex05_sequence_protocol.py`
names itself in an annotation inside the class body, which works without quotes since Python 3.14.

## How to follow along

Run an example from the `examples` folder, for example `python ex06_falsy_trap.py`. A comment such
as `# -> skipped` shows what the line prints.

The function `commit` in `ex06_falsy_trap.py` is marked as an anti-pattern: it shows the mistake,
not code to copy.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. A function starts with `if not batch: return`, to leave early when it gets no batch. What goes
   wrong?
2. Which three methods must a subclass of `collections.abc.Mapping` implement?

Answers:

1. An empty batch is treated as a missing one, and skipped: `not batch` is true for `None` and for
   any container of length zero. Write `if batch is None`.
2. `__getitem__`, `__iter__` and `__len__`. The rest, from `in` to `get` and equality, comes from
   the mixin methods.

## Exercise — A read-only Schema (intermediate)

A `Schema` maps the column names of a table to type names. One schema is shared by every step of an
ingestion pipeline, so no step may modify it; steps that need another schema build a new one.
Rewrite `exercises/exercise_schema/starter.py` so that:

- `Schema(columns)` copies the mapping and strips the column names; type names outside
  `ALLOWED_TYPES` raise `ValueError` naming them.
- A `Schema` is a `Mapping`, not a `MutableMapping`: reading, `in`, iteration in definition order,
  `get` and `items` work; assignment raises `TypeError`.
- It compares equal to a `dict` with the same content; `repr(schema)` is `Schema({'id': 'int'})`.
- `select(*names)` returns a new `Schema` with those columns, in that order; unknown names raise
  `KeyError` naming them.
- `a | b` returns a new `Schema` with the columns of both; a column whose type differs raises
  `ValueError` naming it.

Hint: `Mapping` needs only `__getitem__`, `__iter__` and `__len__`. For `|`, look at what
`{**a, **b}` does.

## Solution

The `solutions/` folder holds the correction shown in the episode. Try the exercise first: the
solution is there to compare your reasoning, not to replace it.
