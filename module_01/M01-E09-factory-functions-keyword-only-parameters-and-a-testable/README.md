# M01-E09 — Factory functions, keyword-only parameters and a testable ChatClient

Companion files for the episode *Factory Functions, Keyword-Only Parameters and a Testable
`ChatClient`*: the four example scripts shown on screen, the three exercises and the
mini-challenge with the code to start from, and their corrections.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex05_factory_function.py` | A factory function picks the class from data through a dictionary, and reports unknown keys with the known ones. |
| `examples/ex06_keyword_only.py` | `*` makes the parameters after it keyword-only; `/` makes those before it positional-only. |
| `examples/ex07_client_naive.py` | A client with swapped positional flags and an environment variable read inside `__init__`. |
| `examples/ex08_client_fixed.py` | The same client with a keyword-only `__init__` and a `from_env(environ)` constructor. |
| `exercises/*/starter.py` | The code each exercise and the mini-challenge start from. |
| `solutions/*/solution.py` | The corrections shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library and make no network call. Some starters
name their own class in an annotation inside the class body, which works without quotes since
Python 3.14.

## How to follow along

Run an example from the `examples` folder, for example `python ex06_keyword_only.py`. A
comment such as `# -> False True` shows what the line prints.

## Pause and predict

The two questions of the episode. Answer each one before you read on.

1. `def f(a, /, b, *, c): ...`. Are the calls `f(1, 2, 3)` and `f(a=1, b=2, c=3)` valid?
2. Why does `ChatClient.from_env(environ)` take the environment as a mapping, instead of
   reading `os.environ` itself?

Answers:

1. No to both. `c` is keyword-only, so the third positional value has nowhere to go; and `a` is
   positional-only, so it cannot be passed by name. `f(1, 2, c=3)` is valid.
2. For testability: a test passes a small dictionary without touching the real environment.

## Exercises

Each exercise is a file to complete in `exercises/`. Try it before you open its solution.

### Exercise 1 — PipelineConfig constructors (easy)

A `PipelineConfig` holds the settings of one `ingest` run, built from a dictionary, a JSON text
or environment variables. Fix `exercise_1_pipeline_config/starter.py` so that:

- `__init__` takes keyword-only arguments: `source` is required; the defaults are
  `batch_size=500`, `max_retries=3`, `dry_run=False` and `output_format="parquet"`.
- An empty source, `batch_size <= 0`, `max_retries < 0`, or a format other than `"parquet"` and
  `"csv"` raises `ValueError`.
- `from_dict(data)` rejects unknown keys with a `ValueError` that names them; `from_json(text)`
  parses a JSON object and delegates to `from_dict`.
- `from_env(environ, *, prefix="INGEST_")` reads `SOURCE`, `BATCH_SIZE`, `MAX_RETRIES`,
  `DRY_RUN` and `OUTPUT_FORMAT` after the prefix, converts them, and ignores other variables.
- A missing source raises `ValueError` naming the variable, such as `INGEST_SOURCE`.
- Booleans are `1/0`, `true/false`, `yes/no`, `on/off`, in any case, surrounding spaces ignored;
  any other text raises `ValueError`.
- Every constructor returns an instance of the class it is called on.

Hint: the unknown keys are a set difference with the list of field names. For the environment, a
small dictionary from each variable suffix to a converter function avoids repeating yourself.

### Exercise 2 — A reader factory by file extension (intermediate)

The classes `Reader`, `CsvReader` and `JsonLinesReader` are given. Complete `register_reader` and
rewrite `open_reader` in `exercise_2_reader_factory/starter.py` so that:

- `open_reader(path)` returns an instance of the reader registered for the extension, ignoring
  case; it opens no file. The CSV and JSON Lines readers keep `.csv` and `.jsonl`.
- An unknown extension raises `ValueError` naming it and listing the known extensions.
- In `register_reader(extension, reader_class, *, replace=False)`, `"avro"`, `".avro"` and
  `" .AVRO "` are one extension.
- An extension that already has a reader raises `ValueError`, unless `replace=True` is passed by
  keyword.

Hint: replace the `if`/`elif` chain with a dictionary from extension to class, and normalize the
extension in one helper that both functions use.

### Exercise 3 — Message named constructors (applied)

`mini_agent` sends a list of messages to an LLM, and every message needs a valid role. Fix
`exercise_3_message/starter.py` so that:

- `Message(role, content, *, name=None)` accepts only the roles in `ROLES` and non-blank content.
- A `"tool"` message needs a `name`; `name` is keyword-only everywhere.
- `Message.system(content)`, `.user(content, *, name=None)`, `.assistant(content)` and
  `.tool(content, *, name)` set the role.
- Every named constructor returns an instance of the class it is called on.
- `to_dict()` returns a new dict with `role` and `content`, plus `name` only when it is set.

Hint: put all the validation in `__init__`. The named constructors only choose the role, and call
`cls`.

### Mini-challenge — Duration and a Timeout subclass

A pipeline reads its time limits from configuration, as texts such as `1h30m`. Complete
`mini_challenge_duration/starter.py` so that:

- `Duration(seconds)` rejects a negative value with `ValueError`; it stores `seconds` as a float.
- `from_seconds(seconds)` and `from_string(text)` return an instance of the class they are called
  on.
- `from_string` reads numbers followed by `h`, `m` or `s`, spaces allowed, in any case: `"1h30m"`
  gives `5400.0`, `"45s"` gives `45.0`, `"2h 5m 10s"` gives `7510.0`.
- Any other text raises `ValueError`: `""`, `"abc"`, `"10"`, `"1h foo"`, `"-5s"`.
- `Timeout.from_string("30s")` is a `Timeout`, and its `.is_exceeded(31)` is `True`.

Hint: a regular expression can find each number and its unit, and a dictionary can give the
seconds of each unit. Then check that nothing else is left once the parts are removed.

## Solutions

The `solutions/` folder holds the corrections shown in the episode, one folder per exercise. Try
each exercise first: the solutions are there to compare your reasoning, not to replace it.
