# M01-E21 — Schema evolution and ConversationMemory v1: Module 1 wrap-up

Companion files for the episode *Schema Evolution and ConversationMemory v1: Module 1 Wrap-Up*:
the three example scripts shown on screen, the code the two exercises start from, and the
corrections of the two exercises and of the mini-challenge.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex08_schema_evolution.py` | A versioned Pydantic model: a `model_validator(mode="before")` migrates version 1 files, unknown keys still fail, and the dump writes version 2. |
| `examples/ex09_memory_v0.py` | Anti-pattern: a memory of dict messages leaks an edit made by a prompt builder. |
| `examples/ex10_memory_v1.py` | `ConversationMemory` v1: frozen messages in a tuple, `add` rebinds, `fork` shares safely. |
| `exercises/exercise_1_versioned_config/starter.py` | The code exercise 1 starts from. |
| `exercises/exercise_2_frozen_messages/starter.py` | The code exercise 2 starts from. |
| `solutions/*/solution.py` | The corrections shown in the episode. |

The mini-challenge has no starter file: it rewrites the hand-written `RecordKey` of M01-E11
(`solutions/exercise_2_record_key/solution.py` in the M01-E11 resources).

## Requirements

Python 3.14. `ex08_schema_evolution.py` also needs Pydantic 2, a third-party library:
`python -m pip install "pydantic>=2.11"`. The other examples and the exercises use only the
standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex10_memory_v1.py`. A comment such
as `# -> 1 2` shows what the line prints.

## Exercise 1 — A versioned configuration (intermediate)

The ingestion pipeline's jobs are described by JSON files written over three years, in three
formats. Every file must keep loading, and saving always writes the current format:

```python
# version 1: no "version" key
{"source": "s3://raw/orders", "batch": 250, "gzip": true}
# version 2
{"version": 2, "source": "s3://raw/orders", "batch_size": 250, "compression": "gzip"}
# version 3, the current one
{"version": 3, "sources": ["s3://raw/orders"], "batch_size": 250,
 "compression": "gzip", "retries": 3}
```

Today `JobConfig` is a plain, mutable dataclass that checks nothing, `load_config` pops the
version from the caller's dictionary and has no migration, and `dump_config` is not written.
Fix `exercises/exercise_1_versioned_config/starter.py` so that:

- `JobConfig` is a frozen, keyword-only dataclass with the same four fields and defaults
  (`batch_size=500`, `compression="none"`, `retries=3`), written with the standard library only.
- `sources` is stored as a tuple, with at least one source; `batch_size >= 1`, `compression` is
  one of `none`, `gzip`, `zstd`, and `retries >= 0`; otherwise `ValueError`.
- `load_config(data)` accepts versions 1, 2 and 3; a dictionary without a `version` key is
  version 1. It fills in the defaults, never modifies its input, and the three formats of the
  same job load to equal configs.
- Unknown keys and unsupported versions raise `ValueError` whose message names them.
- `dump_config(config)` returns a JSON-ready dict in version 3: `json.dumps` can write it as it
  is, and `load_config(dump_config(c)) == c`.

Example: `old = {"source": "s3://raw/orders", "batch": 250, "gzip": True}` loads to
`JobConfig(sources=('s3://raw/orders',), batch_size=250, compression='gzip', retries=3)`;
`dump_config(load_config(old))["version"]` is `3`; `load_config({**old, "batchsize": 10})` raises
a `ValueError` naming `'batchsize'`.

Hint: write one small function per migration step, 1 to 2 and 2 to 3, in a dict keyed by version,
and apply them in a loop, on a copy of the input. `dataclasses.fields(JobConfig)` gives the
names of the current fields: the keys you know.

## Exercise 2 — Frozen messages and tool calls (applied)

The agent exchanges messages and tool calls with an LLM API, and the same objects are shared by
the memory, the prompt builder and the tool runner, so they must be immutable values. The API
sends a tool call as `{"id": "call_1", "function": {"name": "...", "arguments": "<JSON text>"}}`.
Rewrite `Message`, `ToolCall` and `ToolResult` in
`exercises/exercise_2_frozen_messages/starter.py` so that:

- `Message` keeps its rules: a role among `system`, `user`, `assistant` and `tool`, non-blank
  content, and a tool message needs the tool's `name`; otherwise `ValueError`.
- `name` is keyword-only. The named constructors `system`, `user`, `assistant` and `tool` build
  with `cls`, so a subclass gets its own type. `to_dict()` returns the role and the content, plus
  the name when there is one. `Message` is a frozen, slotted, hashable dataclass.
- `ToolCall(id, name, arguments)` is frozen and hashable, and keeps a read-only copy of the
  arguments it receives, nested lists and dicts included. `arguments_dict()` returns a plain,
  independent copy, for JSON.
- `ToolCall.from_api(payload)`: empty arguments mean `{}`; invalid JSON, or JSON that is not an
  object, raises `ValueError` naming the call id.
- `ToolResult` is frozen and keyword-only; `to_message()` returns a tool message named after the
  tool, with `ERROR: ` first when `is_error` is true.

Example: with `payload = {"id": "call_1", "function": {"name": "search", "arguments":
'{"filters": {"tags": ["a"]}}'}}`, `ToolCall.from_api(payload).arguments["filters"]["tags"]` is
`('a',)`, and setting a new key in `arguments["filters"]` raises `TypeError`.
`ToolResult(call_id="call_1", tool_name="search", content="timeout", is_error=True)
.to_message().content` is `'ERROR: timeout'`.

Hint: copy the arguments recursively, with a read-only `types.MappingProxyType` around a new
dict for each mapping, and a tuple for each list. A mapping field breaks the generated hash,
because a mapping is not hashable: exclude it with `field(hash=False)`.

## Mini-challenge — RecordKey as a frozen dataclass

`RecordKey` is the business identity of a customer record: an email, stripped and lower-cased,
and a country code, stripped and upper-cased. M01-E11 wrote its `__init__`, `__repr__`, `__eq__`
and `__hash__` by hand. Rewrite it as a frozen, slotted dataclass, in about ten lines, that
normalizes both fields:

- It compares and hashes like the hand-written class: two keys that differ only in spaces and
  capitals are equal, and a set keeps one of them.
- Its generated repr names both fields, with their normalized values:
  `RecordKey(email=..., country='FR')`, the email lower-cased and stripped.
- A key is not equal to a plain tuple of the same strings.

## Solutions

The `solutions/` folder holds the corrections shown in the episode, one folder per exercise and
one for the mini-challenge. Try each one first: the solutions are there to compare your
reasoning, not to replace it.
