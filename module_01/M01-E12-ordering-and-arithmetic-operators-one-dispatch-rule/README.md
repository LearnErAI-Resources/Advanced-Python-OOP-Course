# M01-E12 — Ordering and arithmetic operators: one dispatch rule

Companion files for the episode *Ordering and Arithmetic Operators: One Dispatch Rule*: the three
example scripts shown on screen, the exercise and the mini-challenge with the code to start from,
and their corrections.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex07_total_ordering.py` | A log level with a natural order: `__eq__`, `__lt__` and `functools.total_ordering`. |
| `examples/ex08_sort_keys.py` | Experiment runs with no single natural order: `attrgetter`, a stable sort and a tuple key. |
| `examples/ex01_money_operators.py` | A money type with `__add__`, `__mul__` and `__rmul__`: new objects, `NotImplemented` and `ValueError`. |
| `exercises/*/starter.py` | The code the exercise and the mini-challenge start from. |
| `solutions/*/solution.py` | The corrections shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library. Several classes name themselves in an
annotation inside the class body, which works without quotes since Python 3.14.

## How to follow along

Run an example from the `examples` folder, for example `python ex07_total_ordering.py`. A comment
such as `# -> True` shows what the line prints.

## Pause and predict

The question of the episode. Choose your answer before you read it.

Experiment runs can be ranked by accuracy or by latency. Do you define `__lt__` in the class (A),
or pass `key=` at each call (B)?

Answer: B. There is no single natural order, so the order belongs to each call, not to the class.

## Exercise — A sortable, loggable TokenUsage (applied)

After each model call, an LLM agent records a `TokenUsage`. A cost report lists the most expensive
calls first, deduplicates retried calls and logs every entry. Fix
`exercises/exercise_token_usage/starter.py` so that:

- Negative token counts raise `ValueError`; `total_tokens` is the sum of the two counts.
- `repr(usage)` shows every field and recreates an equal object:
  `TokenUsage(model='gpt-4o', prompt_tokens=1200, completion_tokens=300, cost_usd=Decimal('0.0105'))`.
- `str(usage)` is `gpt-4o: 1,500 tokens, $0.0105`; `f"{usage:short}"` is `1.5k tok $0.01`; any
  other format specification raises `ValueError`.
- Usages are ordered by cost, then by total tokens. The order is total and consistent with
  equality, even for two usages with the same cost.
- Comparing a usage with another type using `<` raises `TypeError`; equal usages have equal
  hashes, so retried calls deduplicate in a set.
- `most_expensive(usages, n)` returns the `n` most expensive usages, most expensive first.

Hint: write one method that returns the tuple of compared fields, in ordering priority, and use it
in `__eq__`, `__hash__` and `__lt__`.

## Mini-challenge — SemanticVersion

Release tools, model registries and dependency checks compare versions such as `1.9.3` and
`1.10.0`. Fix `exercises/mini_challenge_semantic_version/starter.py` (three numbers only, without
the pre-release and build labels of the full specification) so that:

- `SemanticVersion.parse(text)` strips spaces and accepts an optional leading `v`: `" v1.10.0 "`
  gives `SemanticVersion(1, 10, 0)`.
- Any other text raises `ValueError`: `"1.2"`, `"1.2.3.4"`, `"a.b.c"`, `"1.2.-3"`, `""`. Negative
  numbers passed to the constructor raise `ValueError` too.
- `repr(version)` is `SemanticVersion(1, 10, 0)`; `str(version)` is `1.10.0`.
- Versions compare numerically. Sorted: `0.12.1`, `1.9.3`, `1.9.10`, `1.10.0`.
- Equal versions have equal hashes: a set of `1.0.0`, `v1.0.0` and `1.0.1` holds two versions.

Hint: a regular expression with `fullmatch` and three groups of digits reads the numbers. Compare
tuples of integers, not texts.

## Solutions

The `solutions/` folder holds the corrections shown in the episode. Try the exercise and the
mini-challenge first: the solutions are there to compare your reasoning, not to replace it.
