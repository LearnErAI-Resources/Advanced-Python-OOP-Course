# M02-E04 — Is-a or has-a: the real cost of inheritance

Companion files for the episode *Is-a or Has-a: The Real Cost of Inheritance*: the five example
scripts shown on screen.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex01_batch_inherits_list.py` | Anti-pattern: a batch that inherits from `list`; every inherited method bypasses its rule. |
| `examples/ex02_batch_has_list.py` | The same batch by composition: it holds a list and exposes only what it promises. |
| `examples/ex03_super_init.py` | A subclass that forgets `super().__init__` never gets the attributes of its base. |
| `examples/ex04_override.py` | `typing.override` marks an override; Python checks nothing at run time. |
| `examples/ex05_fragile_base.py` | Anti-pattern: a counting subclass doubles its count when its base changes an internal call. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex02_batch_has_list.py`. A
comment such as `# -> 1 [1]` shows what the line prints.

The method name `wirte` in `ex04_override.py` is misspelled on purpose. The script runs without
an error; a type checker such as mypy, which you install separately, reports the mistake.

## Pause and predict

The question of the episode. Predict the output before you read the answer.

`CountingSink`, in `ex05_fragile_base.py`, adds 1 to its counter in `write`, and the number of
rows in `write_many`. In version 2 of the library, the base's `write_many` calls `self.write` for
each row. What does this print?

```python
sink = CountingSink()                       # ListSink is now version 2
sink.write_many([{"id": 1}, {"id": 2}])
print(len(sink.rows), sink.count)           # ?
```

Answer: `2 4`. Two rows are stored, and the counter says four. `CountingSink.write_many` adds 2,
then the base's `write_many` calls `self.write` for each row. `self` is a `CountingSink`, so the
lookup finds its own `write`, which adds 1 each time.

To see version 1 of the library, replace `self.write(row)` with `self.rows.append(row)` in
`ListSink.write_many`: the same script then prints `2 2`.
