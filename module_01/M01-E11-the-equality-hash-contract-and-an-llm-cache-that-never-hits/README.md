# M01-E11 — The equality-hash contract and an LLM cache that never hits

Companion files for the episode *The Equality-Hash Contract and an LLM Cache That Never Hits*:
the four example scripts shown on screen, the two exercises with the code to start from, and
their corrections.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex05_hash_contract.py` | Defining `__eq__` sets `__hash__` to `None`; hashing the compared field makes the class work in sets and dictionaries. |
| `examples/ex06_mutable_key.py` | A key whose hashed field changes after insertion is lost in its set. |
| `examples/ex09_cache_naive.py` | An LLM response cache whose keys have no `__eq__`: it never hits (anti-pattern). |
| `examples/ex10_cache_fixed.py` | The same cache with a normalized, comparable and hashable key. |
| `exercises/*/starter.py` | The code each exercise starts from. |
| `solutions/*/solution.py` | The corrections shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library. The LLM is a local function: no network
call, no API key. The starter of exercise 2 names its own class in an annotation inside the
class body, which works without quotes since Python 3.14.

## How to follow along

Run an example from the `examples` folder, for example `python ex09_cache_naive.py`. A comment
such as `# -> 2 2` shows what the line prints.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. A class `Tag` defines `__eq__` and no `__hash__`. What happens when you run `{Tag()}`?
2. `key` is a `CustomerKey(17)` used as a dictionary key: `labels = {key: "churned"}`. Then
   `key.customer_id = 42`. Can `key in labels` find it?

Answers:

1. It raises `TypeError`: `Tag` is unhashable, because defining `__eq__` set its `__hash__` to
   `None`.
2. Usually not: the search follows the new hash, while the entry is still filed under the old
   one. Here it prints `False`.

## Exercises

Each exercise is a file to complete in `exercises/`. Try it before you open its solution.

### Exercise 1 — A Price value object (easy)

Prices flow through an order pipeline and appear in logs, reports and dictionary keys. Fix
`exercise_1_price/starter.py` so that:

- `Price(amount, currency)` accepts a `Decimal`, `int` or `str` amount and stores it as a
  `Decimal` with two decimals; a `float` raises `TypeError`.
- The currency is stripped and upper-cased; anything but three letters raises `ValueError`.
- `repr(price)` is `Price('1234.50', 'USD')`, and evaluating it recreates an equal price.
- `str(price)` and `f"{price}"` give `1234.50 USD`; `f"{price:,.2f}"` gives `1,234.50 USD`.
- Two prices are equal only with the same amount and the same currency; `__eq__` returns
  `NotImplemented` for other types; equal prices have equal hashes.

Hint: `Decimal.quantize(Decimal("0.01"))` fixes two decimals, and `format` applied to a
`Decimal` understands `,.2f`.

### Exercise 2 — RecordKey for deduplication (intermediate)

The same customer reaches an ingestion pipeline from several sources, with different spellings.
Fix `exercise_2_record_key/starter.py` so that:

- Two `RecordKey(email, country)` are equal when their emails match once stripped and
  lower-cased, and their countries match once stripped and upper-cased.
- `repr(key)` is `RecordKey('a@example.com', 'FR')`; equal keys have equal hashes; `__eq__` returns
  `NotImplemented` for other types.
- `RecordKey.from_record(record)` raises `ValueError` naming every missing or empty field among
  `email` and `country`.
- `deduplicate(records)` keeps the first record of each key, in input order, and returns copies.
- `group_by_key(records)` maps each key to copies of all its records, in input order.

Hint: normalize in `__init__`, so that `__eq__` and `__hash__` only compare stored fields. A set
of seen keys replaces the list.

## Solutions

The `solutions/` folder holds the corrections shown in the episode, one folder per exercise. Try
each exercise first: the solutions are there to compare your reasoning, not to replace it.
