# M01-E04 — The counter trap, attribute lookup and a leaking API key

Companion files for the episode *The Counter Trap, Attribute Lookup and a Leaking API Key*:
the four example scripts shown on screen, the three exercises with the code to start from,
and the corrections of the exercises and of the mini-challenge.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex06_counter_trap.py` | `self.created += 1` reads the class but writes the instance; the fix writes through the class. |
| `examples/ex07_lookup_order.py` | Lookup goes instance, class, base classes in `__mro__` order; `getattr` with a default; `AttributeError`. |
| `examples/ex08_chat_client_naive.py` | A chat client whose headers dictionary, stored on the class, leaks API keys between users. |
| `examples/ex09_chat_client_fixed.py` | Immutable defaults on the class (`MappingProxyType`), per-client headers built in `__init__`. |
| `exercises/exercise_N_*/starter.py` | The code each exercise starts from. |
| `solutions/exercise_N_*/solution.py` | The corrections shown in the episode. |
| `solutions/mini_challenge_tracked/solution.py` | The correction of the mini-challenge. |

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex06_counter_trap.py`. A
comment such as `# -> 0` shows what the line prints.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. `class A: n = 0`, then `a = A()` and `a.n += 1`. What are `A.n` and `vars(a)`?
2. `class A: x = 1`, `class B(A): pass`, then `B.x = 2`. What is `A.x`?

Answers:

1. `0` and `{'n': 1}`. The read found the class value, and the write went to the instance:
   the counter trap in two lines.
2. `1`. Assigning on `B` writes to `B`'s own namespace; the base class is untouched, exactly
   as an assignment on an instance leaves its class untouched.

## Exercises

Each exercise is a file to complete in `exercises/`. Try it before you open its solution.

### Exercise 1 — Fix the IngestionJob counter and defaults (easy)

In `ingest`, an `IngestionJob` is one run of the pipeline over a source file. Operators report
that every job is job number one, that the class counter stays at zero, and that jobs fail
because of other jobs' errors. Fix the class in `exercise_1_ingestion_job/starter.py`, keeping
its names, so that:

- `IngestionJob.jobs_created` counts every job; no instance stores its own copy of the counter.
- `job_number` is 1, 2, 3… in creation order.
- Each job has its own `errors` list; `record_error()` affects that job only.
- `status` is `"pending"` for a new job; `finish()` sets `"failed"` or `"done"` on that job only.

Hint: two attributes must move. One belongs to the class and must be written through the class
name; the other must be created in `__init__`, for each job.

### Exercise 2 — Per-instance vs shared settings (intermediate)

`PipelineSettings` keeps three defaults on the class, shared by every run, and a run may
override them. Complete `exercise_2_pipeline_settings/starter.py` so that:

- The defaults stay class attributes; `PipelineSettings(**overrides)` stores the overrides on
  the instance.
- An unknown setting name raises `ValueError`, with that name in the message.
- `is_overridden(name)` is `True` only if the run has its own value, even when it equals the
  default.
- `effective()` returns a new dict of every setting, with the value that applies to this run.
- `reset(name)` removes the run's override; without an override, it does nothing.
- Changing a class default reaches every run that does not override it.

Hint: comparing values cannot tell an override equal to the default from no override at all.
Look at where the value lives instead: `vars(self)` is a real dictionary, so you can also pop
an entry from it. To check your work, a run created with `batch_size=500` (the default value)
must still report `is_overridden("batch_size")` as `True`, and a misspelled setting must raise
`ValueError` naming it.

### Exercise 3 — Session isolation checks for an agent memory (applied)

Several teams write conversation-memory classes for `mini_agent`, and before one is deployed,
a checker must prove that sessions cannot leak into each other. Every class the checker
receives has this interface:

- `memory_cls(session_id, messages=None)`: a new session, optionally started from a list of
  messages;
- `add(role, content)`: appends one message;
- `history()`: the messages, oldest first, as dicts with the keys `"role"` and `"content"`.

`find_isolation_bugs(memory_cls)` in `exercise_3_isolation_checks/starter.py` returns the codes
of the failed checks, in the order of `CHECKS`; a correct class gives an empty list. The first
check, `"shared-history"`, is written for you. Write the other three, with fresh instances for
each check so that one bug cannot hide or fake another:

- `"mutable-class-attribute"`: the class itself stores a list, dict or set. `vars()` of the
  class shows what it stores; skip the names that start and end with two underscores.
- `"leaky-history"`: editing the list returned by `history()`, or a message in it, changes the
  memory.
- `"seed-aliasing"`: adding a message modifies the `messages` list passed to the constructor.

Hint for `"leaky-history"`: save a deep copy of `history()` first, then edit a second result,
and compare. To try your checker, run it on a correct memory class: it must return an empty
list. Then change only that class's `history()` so that it returns the stored list itself: the
checker must report `"leaky-history"`, and nothing else.

### Mini-challenge — a Tracked base class

Write a base class, `Tracked`, such that every class derived from it counts its own direct
instances, without the subclasses declaring anything. Create two instances of one subclass and
one of another: each class reports its own count (`instances`), and `Tracked`'s own count is
not mixed with theirs. Remember the `type(self)` variant from the start of the episode.

## Solutions

The `solutions/` folder holds the corrections shown in the episode, one folder per exercise,
plus the mini-challenge. Try each exercise first: the solutions are there to compare your
reasoning, not to replace it.
