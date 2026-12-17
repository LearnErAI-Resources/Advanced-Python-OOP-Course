# M01-E15 — When not to overload, and a conversation window for mini_agent

Companion files for the episode *When Not to Overload, and a Conversation Window for
`mini_agent`*: the three example scripts shown on screen, the two exercises and the
mini-challenge with the code to start from, and their corrections.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex08_when_not_to_overload.py` | A `>>` operator that changes its left operand (anti-pattern), and the same operation with a name. |
| `examples/ex09_window_naive.py` | A conversation window that subclasses `list`: slices and `+` lose the token budget (anti-pattern). |
| `examples/ex10_window_fixed.py` | The same window with composition and `collections.abc.Sequence`: every operation keeps the type and the budget. |
| `exercises/*/starter.py` | The code each exercise and the mini-challenge start from. |
| `solutions/*/solution.py` | The corrections shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library: no network call, no API key. Several
classes name themselves in an annotation inside the class body, which works without quotes since
Python 3.14.

## How to follow along

Run an example from the `examples` folder, for example `python ex09_window_naive.py`. A comment
such as `# -> list` shows what the line prints.

## Pause and predict

The question of the episode. Predict the answer before you read it.

```python
class Rows(list): pass
rows = Rows([1, 2, 3])
rows[:2]   # which type?
```

Answer: `list`. Slicing comes from `list` and ignores the subclass. To get a `Rows` back, the
class must build it itself, with `type(self)(...)`, in its own `__getitem__`.

## Exercise 1 — A Batch whose slices stay batches (easy)

An ingestion pipeline processes records in batches, and each batch remembers its source so that
errors can be traced. Rewrite `exercises/exercise_1_batch/starter.py` so that:

- `Batch(rows, *, source)` stores copies of the rows: editing the caller's rows, or a row returned
  by the batch, does not change the batch.
- `len()`, indexes and negative indexes work; a slice returns a `Batch` with the same source.
- `Batch` is a `collections.abc.Sequence`: `in`, `index`, `count` and `reversed` work.
- `a + b` returns a `Batch`: the source stays when both are equal, and becomes `"a.csv+b.csv"`
  otherwise. Adding a plain `list` raises `TypeError`.
- Two batches are equal when their sources and their rows are equal; `repr(batch)` is
  `Batch(source='orders.csv', size=3)`.

Hint: follow `MessageWindow` in `ex10_window_fixed.py`: a private list, `Sequence` as the base
class and a slice check in `__getitem__`.

## Exercise 2 — Embedding arithmetic with a cosine helper (applied)

An LLM agent retrieves documents by comparing embedding vectors. Fix
`exercises/exercise_2_embedding/starter.py`, in pure Python, so that:

- `Embedding(values)` stores an immutable tuple of floats; an empty embedding raises `ValueError`.
- `len()`, iteration, `int` indexes (no slices), `==` and hashing work; `repr(embedding)` is
  `Embedding([1.0, 0.5])`.
- `+` and `-` between embeddings of the same size return new ones; different sizes raise
  `ValueError` showing both, such as `3 vs 2`.
- `embedding * number`, `number * embedding` and `embedding / number` work; other operand types,
  `bool` included, raise `TypeError`.
- `sum(embeddings)` works without a start value.
- `cosine(other)` returns the cosine similarity; a zero vector or a size mismatch raises
  `ValueError`.
- `centroid(embeddings)` returns the average; no embeddings raises `ValueError`.

Hint: `zip(..., strict=True)` raises when the sizes differ, but check the sizes yourself first, to
produce a clear message. And remember that `bool` is a subclass of `int`.

## Mini-challenge — DateRange

Reports and pipelines often work on periods of days. Fix
`exercises/mini_challenge_date_range/starter.py` so that:

- `DateRange(start, end)` covers the days from `start` included to `end` excluded; an `end` before
  `start` raises `ValueError`.
- `len()` gives the number of days; `in` tests a `date`, and anything else is not in the range.
- Iteration gives each day, in order.
- `a & b` is the overlap of two ranges; ranges that do not overlap give an empty, falsy range.
- Equal ranges compare equal and have equal hashes.

Hint: a day is in the range when `start <= day < end`. For the overlap, never let the end come
before the start. `__iter__` can return `iter()` of a list of days, built with `timedelta(days=n)`.

## Solutions

The `solutions/` folder holds the corrections shown in the episode, one folder per exercise. Try
each exercise first: the solutions are there to compare your reasoning, not to replace it.
