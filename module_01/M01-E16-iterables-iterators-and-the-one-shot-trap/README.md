# M01-E16 — Iterables, iterators and the one-shot trap

Companion files for the episode *Iterables, Iterators and the One-Shot Trap*. They are the three
example scripts shown on screen, so you can run them, change a line and predict the result before
you run it again.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_iter_next.py` | What a `for` loop does, by hand: `iter()` once, then `next()` until `StopIteration`. |
| `examples/ex02_custom_iterator.py` | An iterable, `BackoffSchedule`, that returns a fresh iterator, `BackoffIterator`, for each pass. |
| `examples/ex03_one_shot_trap.py` | A generator consumed by a first loop: the second loop sees nothing. The fix is a reusable iterable. |

## Requirements

Python 3.14. The scripts use only the standard library. The CSV data of `ex03_one_shot_trap.py` is
inside the script: there is no file to download.

## How to follow along

Run a script from the `examples` folder, for example `python ex03_one_shot_trap.py`. A comment
such as `# -> 16.75 0` shows what the line prints.

Two changes to try, after predicting the result:

- In `ex03_one_shot_trap.py`, replace `rows = parse(LINES)` with `rows = list(parse(LINES))`: the
  first print shows `16.75 3`, because a list can be iterated as often as you like.
- In the same file, replace `OrderSource(LINES)` with `OrderSource(iter(LINES))`: the last print
  shows `16.75 0`. The source is reusable only if what it stores is reusable.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. `gen = (x for x in range(3))`. You call `list(gen)` twice. What does the second call return?
2. A container class defines `__iter__`, and returns `self`. Why is this a bug?

Answers:

1. `[]`. A generator is an iterator: the first call consumed its three values, and once exhausted,
   it stays exhausted.
2. Two loops over the container would share one position. A container's `__iter__` should return a
   fresh iterator for each loop. Returning `self` is right for an iterator, not for a container.
