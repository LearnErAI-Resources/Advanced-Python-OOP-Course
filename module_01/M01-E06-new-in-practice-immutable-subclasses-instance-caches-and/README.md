# M01-E06 — __new__ in practice: immutable subclasses, instance caches and singletons

Companion files for the episode *`__new__` in Practice: Immutable Subclasses, Instance Caches
and Singletons*: the three example scripts shown on screen, the two exercises with the code to
start from, and their corrections.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex04_immutable_subclass.py` | `__init__` cannot change the value of a `float` subclass; `Percentage` sets it in `__new__`. |
| `examples/ex05_instance_cache.py` | A cache in `__new__` returns the same object, but `__init__` resets it; `CachedCurrency` initializes in `__new__`. |
| `examples/ex06_module_vs_singleton.py` | A singleton class falls into the same trap; a module-level instance or a `functools.cache` function does not. |
| `exercises/exercise_N_*/starter.py` | The code each exercise starts from. |
| `solutions/exercise_N_*/solution.py` | The corrections shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library. `ex05_instance_cache.py` names its own
class in a class-body annotation, which works without quotes since Python 3.14.

## How to follow along

Run an example from the `examples` folder, for example `python ex04_immutable_subclass.py`. A
comment such as `# -> 85.0` shows what the line prints.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. `class Upper(str):` with `def __init__(self, s): self = s.upper()`. What is `Upper("a")`?
2. With the first `Currency` class (a cache in `__new__`, and an `__init__`):
   `a = Currency("eur")`, `a.code = "EURO"`, `b = Currency("Eur")`. What is `a.code` now?

Answers:

1. Still `'a'`. The value was fixed by `str.__new__`; the assignment in `__init__` only rebinds
   a local name.
2. `'EUR'`. `__new__` returned the cached object, so `b is a`, and `__init__` ran again on it
   and re-initialized it.

## Exercises

Each exercise is a file to complete in `exercises/`. Try it before you open its solution.

### Exercise 1 — A normalized ColumnName(str) (intermediate)

Column names arrive from spreadsheets with spaces, capitals and punctuation. Write
`ColumnName` in `exercise_1_column_name/starter.py`, a subclass of `str` whose value is the
normalized snake_case name, so that it remains a real string, usable as a dictionary key and
with every string method. The exact rules:

- Lower case; every run of spaces, punctuation or underscores becomes one `_`; no `_` at either
  end; accented letters are kept.
- No letter or digit left, or a leading digit: `ValueError`.
- `.original` keeps the raw input; `ColumnName(ColumnName(raw))` keeps the first raw spelling.

Examples: `" Order Date "` becomes `order_date`, `"Customer-ID"` becomes `customer_id`, and
`"unit__price ($)"` becomes `unit_price`.

Hint: the value of a `str` cannot change once the object exists, so the normalization must
happen in `__new__`. The regular expression `[\W_]+` matches runs of non-word characters and
underscores.

### Exercise 2 — An interned ModelId for an LLM agent (applied)

In `mini_agent`, a cost tracker counts calls on `ModelId` objects, so every spelling of a model
id must give the same object, and that object must never be reset. Fix the class and the
function `known_model_ids` in `exercise_2_model_id/starter.py` so that:

- Lower case, no spaces around the provider or the name: `"OpenAI/GPT-4o"` and
  `" openai / gpt-4o "` give the same object.
- Exactly one `/`, with a non-empty provider and name; otherwise `ValueError`, and nothing is
  registered.
- `provider`, `name` and `key` hold the normalized parts; `record_call()` adds one to `calls`;
  a new lookup never resets it.
- `known_model_ids()`, today `return list(ModelId._registry)`, returns a new, sorted list of
  the keys.

To check your fix: create `ModelId("OpenAI/GPT-4o")`, record one call, and look the id up again
with the other spelling. You must get the same object, still at one call. An id with an empty
name, such as `"openai/"`, must raise `ValueError`.

Hint: normalize before you look up the cache, validate before you insert, and remove
`__init__`, as in the instance cache of the episode.

## Solutions

The `solutions/` folder holds the corrections shown in the episode, one folder per exercise. Try
each exercise first: the solutions are there to compare your reasoning, not to replace it.
