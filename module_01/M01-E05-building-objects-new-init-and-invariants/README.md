# M01-E05 — Building objects: __new__, __init__ and invariants

Companion files for the episode *Building Objects: `__new__`, `__init__` and Invariants*: the
three example scripts shown on screen, the exercise with the code to start from, and its
correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_two_steps.py` | Calling a class runs `__new__`, which creates a blank instance, then `__init__`, which fills it. |
| `examples/ex02_validated_init.py` | `__init__` checks its arguments in local variables, then stores them: a valid object or no object. |
| `examples/ex03_io_outside_init.py` | The class is built from data; reading the file lives in a function next to it. |
| `exercises/exercise_dataset_schema/starter.py` | The code the exercise starts from. |
| `solutions/exercise_dataset_schema/solution.py` | The correction shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex02_validated_init.py`. A
comment such as `# -> 0.8 0.1` shows what the line prints. The `print` inside `__new__` in
`ex01_two_steps.py` only traces the call; it is not a pattern to copy.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. `class Job:` with `def __new__(cls): return 42` and `def __init__(self): print(1)`. Does
   `__init__` run when you call `Job()`?
2. An `OrderFileReader` opens its file in `__init__` (`self.file = open(path)`). Why should
   `__init__` not open a file?

Answers:

1. No. `__init__` runs only if `__new__` returns an instance of the class. Here it returns an
   `int`, so nothing is printed, and the call gives back `42`.
2. Three costs: the object cannot be built without the file; every test that builds one
   becomes slower; and if `__init__` fails after opening the file, the caller has no object to
   close, so the file can stay open for a long time.

## Exercise — a validated DatasetSchema (easy)

In `ingest`, a `DatasetSchema` describes a dataset: a name, and a mapping from column names to
type names. Today, invalid schemas get through and fail much later, deep inside the pipeline.
Rewrite `__init__` in `exercises/exercise_dataset_schema/starter.py`, keeping the class, its
names and `column_names`, so that:

- The name and every column name are stripped of surrounding spaces; an empty name, an empty
  column name, or a schema without any column is rejected.
- Column names are unique, ignoring case and surrounding spaces.
- Every type is in `ALLOWED_TYPES`; the error for an unknown type names the column and the
  type.
- Every problem is reported at once, in a single `ValueError`.
- The schema keeps its own copy of the mapping; no attribute is assigned unless the whole
  schema is valid.

To check your constructor: a schema named `" orders "` with the columns `id` and `" amount "`
gives the name `orders` and the columns `id` and `amount`. A schema with an empty name and a
column of type `uuid` raises a single `ValueError` that reports both problems.

Hint: collect the problems in a list, while you build a local dictionary of clean columns. At
the end, raise if the list is not empty, and assign otherwise.

## Solution

`solutions/exercise_dataset_schema/solution.py` holds the correction shown in the episode. Try
the exercise first: the solution is there to compare your reasoning, not to replace it.
