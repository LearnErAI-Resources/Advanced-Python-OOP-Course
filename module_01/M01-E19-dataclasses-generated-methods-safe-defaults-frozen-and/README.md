# M01-E19 — Dataclasses: generated methods, safe defaults, frozen and slotted models

Companion files for the episode *Dataclasses: Generated Methods, Safe Defaults, Frozen and
Slotted Models*: the five example scripts shown on screen.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/chunk_dataclass.py` | The chunk of a RAG chunker as a dataclass: the generated `__init__`, `__repr__` and `__eq__`; annotations are not checked at runtime. |
| `examples/ex01_dataclass_basics.py` | A default value, value equality, `__hash__` set to `None` while instances are mutable. |
| `examples/ex02_factory_post_init.py` | `kw_only=True`, `field(default_factory=list)`, validation in `__post_init__`, a mutable default refused. |
| `examples/ex03_frozen_slots.py` | `frozen=True`, `slots=True` and `order=True`: no assignment, a hash, no `__dict__`, tuple ordering. |
| `examples/ex04_frozen_collections.py` | A frozen dataclass with a list field still changes and cannot be hashed; the fix converts its collections. |

The hand-written `Chunk` class shown at the start of the episode is the correction of exercise 2
of M01-E17 (`solutions/exercise_2_chunker/solution.py` in the M01-E17 resources).

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex01_dataclass_basics.py`. A
comment such as `# -> 5` shows what the line prints.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. The `dataclass` decorator refuses this class. Why? What would go wrong if it accepted it?

   ```python
   @dataclass
   class Order:
       tags: list[str] = []
   ```

2. This order is frozen, and its tags are a list. Can you hash it? Is it immutable?

   ```python
   @dataclass(frozen=True)
   class Order:
       tags: list[str]
   ```

Answers:

1. The list would be shared by every instance: one list, made once, for every order.
   `field(default_factory=list)` creates one list per instance. The decorator notices because a
   list is unhashable, which it takes as the sign of a mutable default.
2. No, and no. The class has a generated `__hash__`, but hashing an order raises a `TypeError`,
   because it hashes the list. And the list's contents can change, even though the field cannot
   be reassigned. Convert it to a tuple in `__post_init__`.
