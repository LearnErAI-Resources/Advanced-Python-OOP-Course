# M02-E02 — Invariants on every path

Companion files for the episode *Invariants on Every Path*: the three example scripts shown on
screen, the code the exercise starts from, and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex08_init_only_check.py` | Anti-pattern: a rule checked in `__init__` only, broken by one later assignment. |
| `examples/ex09_single_check_path.py` | One check used by the constructor, both setters and `resize`, which changes two related fields in one step. |
| `examples/ex10_leaky_property.py` | A property that returns the internal dict bypasses every rule; a `MappingProxyType` is a read-only view. |
| `exercises/exercise_retry_policy/starter.py` | The code the exercise starts from. |
| `solutions/exercise_retry_policy/solution.py` | The correction shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex09_single_check_path.py`.
A comment such as `# -> 200 50` shows what the line prints.

## Exercise — A validated RetryPolicy

`RetryPolicy` holds the retry settings of a remote call: how many retries, a base delay and a
maximum delay, in seconds. Its three arguments are keyword-only, with defaults: 3 retries, 0.5
and 30 seconds. Today, the three values are plain attributes, and nothing checks them, at
construction or afterwards. Change `exercises/exercise_retry_policy/starter.py` so that:

- `max_retries` is an `int`, 0 or more; a `bool` is rejected.
- `base_delay_s` and `max_delay_s` are numbers (`int` or `float`), 0 or more; not a `bool`, and
  not NaN.
- `base_delay_s` never exceeds `max_delay_s`, whichever of the two changes.
- A value of the wrong type raises `TypeError`; a value of the right type that breaks a rule
  raises `ValueError`, including the rule over the two delays.
- Construction and every setter use one shared validation method, and a refused update leaves
  the policy exactly as it was.

Expected behavior:

```python
policy = RetryPolicy(base_delay_s=1.0, max_delay_s=10.0)
policy.max_delay_s = 0.5     # ValueError: base_delay_s above max_delay_s
policy.base_delay_s = 20     # ValueError: the same rule, from the other side
policy        # RetryPolicy(max_retries=3, base_delay_s=1.0, max_delay_s=10.0)
RetryPolicy(max_retries=True)            # TypeError: a bool is not a count
RetryPolicy(max_delay_s=float("nan"))    # ValueError: NaN is not a delay
```

Hint: give the validation method the three candidate values as parameters, rather than reading
them from the object. Each setter then passes its new value, together with the two current ones.
And remember that `True` is an `int`: test for a `bool` first.

The automated tests mentioned in the episode are not part of these files. The rules and the
expected behavior above are enough to check your version.

## Solution

The `solutions/` folder holds the correction shown in the episode. Try the exercise first: the
solution is there to compare your reasoning, not to replace it.
