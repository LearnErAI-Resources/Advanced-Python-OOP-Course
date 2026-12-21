# M02-E07 — Fixing the reader diamond, and small mixins

Companion files for the episode *Fixing the Reader Diamond, and Small Mixins*: the four example
scripts shown on screen, the code the exercise starts from, and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex10_reader_diamond_naive.py` | Anti-pattern: every parent calls the base by name; two sessions, an empty cache. |
| `examples/ex11_reader_diamond_cooperative.py` | The same diamond with `super()`, keyword arguments and a root class: one session, a cache that works. |
| `examples/ex08_json_mixin.py` | A small mixin: one capability, no state, a documented requirement on its host. |
| `examples/ex09_alternatives.py` | The same capability without a mixin: a class decorator, then a function. |
| `exercises/exercise_logging_by_composition/starter.py` | The code the exercise starts from. |
| `solutions/exercise_logging_by_composition/solution.py` | The correction shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library; the network of the reader examples is
simulated in memory.

## How to follow along

Run an example from the `examples` folder, for example `python ex11_reader_diamond_cooperative.py`.
A comment such as `# -> 2 1` shows what the line prints.

## Exercise — Replace a stateful logging mixin with composition

The ingest pipeline writes rows through `CsvSink` and `JsonLinesSink`, classes of a shared
library that you may not edit. Logging was added with `LoggingMixin`, a mixin with state: its
`__init__` creates `self.events`. It works in one base order only, it writes an `events`
attribute into the sink itself, and two sinks cannot share one log. Replace `LoggingMixin` and
`LoggedCsvSink` with composition, in `exercises/exercise_logging_by_composition/starter.py`:

- `EventLog()` keeps events in order: `record(event)` appends a string, and the read-only
  property `events` returns them as a tuple.
- `LoggedSink(sink, log, *, name)` wraps any sink that has `write_many(rows)` and `getvalue()`;
  `name` is keyword-only.
- `write_many(rows)` forwards the rows to the sink, then records `"<name>: wrote <n> rows"`;
  `getvalue()` returns the sink's value.
- `LoggedSink` inherits from no sink class and adds no attribute to the wrapped sink. One
  `EventLog` can be shared by several `LoggedSink` objects.

Expected behavior:

```python
log = EventLog()
orders = LoggedSink(CsvSink(), log, name="orders")
lines = LoggedSink(JsonLinesSink(), log, name="lines")
orders.write_many([{"id": 1}, {"id": 2}])
lines.write_many([{"id": 3}])
log.events          # ('orders: wrote 2 rows', 'lines: wrote 1 rows')
orders.getvalue()   # 'id\n1\n2\n'
```

Hint: `EventLog` stores a private list. `LoggedSink` stores three things, the sink, the log and
the name, and forwards two methods.

## Solution

The `solutions/` folder holds the correction shown in the episode. Try the exercise first: the
solution is there to compare your reasoning, not to replace it.
