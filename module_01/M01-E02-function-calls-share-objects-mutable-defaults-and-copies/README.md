# M01-E02 — Function calls share objects: mutable defaults and copies

Companion files for the episode *Function Calls Share Objects: Mutable Defaults and Copies*.
They are the five example scripts and the three exercise starters shown on screen, and a
solution for each exercise.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex07_call_by_sharing.py` | A parameter is a new name for the caller's object: mutation is visible, rebinding is not. |
| `examples/ex08_mutable_default.py` | A default list is created once, when `def` runs; the fix with `None`. |
| `examples/ex09_shallow_vs_deep.py` | A shallow copy shares nested objects, a deep copy does not, a targeted copy copies only what changes. |
| `examples/ex10_partition_naive.py` | A partition function with two bugs: one shared list for every key, and edited input. |
| `examples/ex11_partition_fixed.py` | The fixed version: one list per key, a new dict per order, the input untouched. |
| `exercises/exercise_1_lineage_helpers/starter.py` | Exercise 1 starter (easy). |
| `exercises/exercise_2_record_normalization/starter.py` | Exercise 2 starter (intermediate). |
| `exercises/exercise_3_conversation_memory/starter.py` | Exercise 3 starter (applied). |
| `solutions/exercise_1_lineage_helpers/solution.py` | A solution to exercise 1. |
| `solutions/exercise_2_record_normalization/solution.py` | A solution to exercise 2. |
| `solutions/exercise_3_conversation_memory/solution.py` | A solution to exercise 3. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run a script from the `examples` folder, for example `python ex08_mutable_default.py`. A
comment such as `# -> ['load', 'load']` shows what the line prints.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. Which signature should you use: `def f(x, seen=set())` or `def f(x, seen=None)`?
2. `d = {"a": [1]}`, then `c = dict(d)`, then `c["a"].append(2)`. Does `d` change?

Answers:

1. `seen=None`. A `set()` default is created once, when `def` runs, and every call that omits
   the argument shares it.
2. Yes. `dict(d)` is a shallow copy: `c` is a new dictionary, but both hold the same list.

## Exercises

Each starter contains bugs. Fix them so that the requirements below hold. Try each exercise
on your own first, and check your result against the requirements; open the `solutions`
folder only afterwards. A solution is one correct answer, not the only one.

**Exercise 1: fix the lineage helpers.**

- `start_lineage` returns the upstream steps, then `"load:<source>"`; two calls never share a list.
- `add_step` returns a new list; the caller's lineage is unchanged.
- `fork_lineage` returns `branches` independent lists.
- No function modifies a list passed in by its caller.

**Exercise 2: non-mutating record normalization.**

- `normalize_record(record, defaults=None)` returns a new dict: `email` stripped and
  lower-cased; `tags` stripped, lower-cased, duplicates removed in order.
  Example: tags `[" VIP", "vip ", "new"]` become `["vip", "new"]`.
- Defaults fill absent keys only: a key present with `None` keeps `None`.
- `record`, its `tags` and `defaults` are never modified; no two records share a list taken
  from `defaults`.
- `get_field(record, key)` raises `KeyError` if `key` is absent; `get_field(record, key,
  default)` returns `default`, even `None`.

**Exercise 3: a conversation memory that leaks.**

- Two sessions created without `messages` never share history.
- The memory never stores a list or dict the caller owns: the seed is never modified, later
  edits to it do not leak in, one seed can start several sessions.
- Editing the list returned by `history()`, or a message in it, does not change the memory.
- `fork(session_id)` returns a session that starts with the same messages, then evolves
  independently.

**Mini-challenge.** Write `merge_configs(base, override)`, which returns `base` updated by
`override`, merging nested dictionaries recursively. Neither input may be modified, and the
result must share no list or dictionary with them. It has no solution file: compare your
result with the requirements above.

## Solutions

`solutions/exercise_N_.../solution.py` holds a solution for each exercise, with the same
functions and class as its starter. Each file uses only the standard library and can be
imported or run on its own, for example `python solution.py` from its folder.
