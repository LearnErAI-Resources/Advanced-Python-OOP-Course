# M02-E03 — Tell, Don't Ask: a TokenBudget that enforces its own rule

Companion files for the episode *Tell, Don't Ask: A TokenBudget That Enforces Its Own Rule*: the
four example scripts shown on screen, the code the exercise starts from, and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex11_ask.py` | Anti-pattern: callers read the buffer and apply its capacity rule themselves; one of them forgets it. |
| `examples/ex12_tell.py` | The buffer applies its own rule: callers tell it to add a row, and it accepts or refuses. |
| `examples/ex13_memory_v1_gaps.py` | The rules that `ConversationMemory` v1 does not protect. |
| `examples/ex14_memory_v2.py` | `ConversationMemory` v2: a read-only `session_id`, one check for every message, a computed `system_prompt`. |
| `exercises/exercise_token_budget/starter.py` | The code the exercise starts from. |
| `solutions/exercise_token_budget/solution.py` | The correction shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex12_tell.py`. A comment such as
`# -> 1` shows what the line prints.

## Exercise — A TokenBudget that never goes negative

An agent run gets a token budget: every call to the model spends the tokens it used, and the
agent must stop before the budget is exceeded. Today the three counters are public, `spend`
subtracts without any check, and nothing stops `remaining` from going below zero. Rewrite
`TokenBudget` in `exercises/exercise_token_budget/starter.py` so that it enforces its own rule:

- `TokenBudget(limit)`: `limit` is an `int` greater than 0; a `bool` is rejected.
- `limit`, `used` and `remaining` are read-only properties, and `remaining` is never negative.
- `spend(tokens)` takes an `int`, 0 or more, not a `bool`. If the tokens exceed what remains, it
  raises `ValueError` and changes nothing.
- `can_afford(tokens)` returns `True` exactly when `spend(tokens)` would succeed, and validates
  the count the same way.
- `spend_usage(usage)` spends `usage.total_tokens`. The `TokenUsage` class is given.
- A count of the wrong type raises `TypeError`; a count of the right type that breaks a rule (a
  negative count, a zero limit, an overspend) raises `ValueError`.

Expected behavior:

```python
budget = TokenBudget(1000)
budget.spend(900)
budget.spend(101)                # ValueError: more than the 100 remaining
budget.used, budget.remaining    # (900, 100): the refused call changed nothing
budget.can_afford(100)           # True: exactly what spend would accept
budget.remaining = 5             # AttributeError: read-only
budget.spend(-1)                 # ValueError: a negative count
budget.spend(2.5)                # TypeError: not an int
TokenBudget(True)                # TypeError: a bool is not a limit
```

Hint: store only how many tokens are used, and compute what remains from it. Let `spend` call
`can_afford`, so that both apply the same rule.

The automated tests mentioned in the episode are not part of these files. The rules and the
expected behavior above are enough to check your version.

One limit of the correction: it is made for one caller at a time. Sharing a budget between
threads or concurrent tasks would need a lock.

## Solution

The `solutions/` folder holds the correction shown in the episode. Try the exercise first: the
solution is there to compare your reasoning, not to replace it.
