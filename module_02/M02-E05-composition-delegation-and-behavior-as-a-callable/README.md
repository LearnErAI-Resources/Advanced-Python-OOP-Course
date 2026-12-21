# M02-E05 — Composition, delegation and behavior as a callable

Companion files for the episode *Composition, Delegation and Behavior as a Callable*: the four
example scripts shown on screen, the code the exercise starts from, and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex06_counting_by_delegation.py` | A counter that holds a sink and forwards each call once, instead of inheriting from it. |
| `examples/ex07_subclass_per_variant.py` | Anti-pattern: one subclass for each deduplication key. |
| `examples/ex08_callable_behavior.py` | One class that receives the key as a function. |
| `examples/ex09_function_is_enough.py` | A class with no state and one method is a function in disguise. |
| `exercises/exercise_source_and_parser/starter.py` | The code the exercise starts from. |
| `solutions/exercise_source_and_parser/solution.py` | The correction shown in the episode. |

The sample addresses use the domain `example.com`, reserved for documentation, where the video
shows a shorter one. The `RecordSink` class of the episode is a design shown on a slide: it has
no file here.

## Requirements

Python 3.14. The scripts use only the standard library.

## How to follow along

Run an example from the `examples` folder, for example `python ex08_callable_behavior.py`. A
comment such as `# -> 2` shows what the line prints.

## Exercise — From a loader hierarchy to a source and a parser

The ingest pipeline loads records from local files and from an object store, such as S3 in
production. Here, `ObjectStore` stands in for that store, in memory, and counts the downloads in
`gets`. `CsvLoader` reads and parses a local CSV file. `S3CsvLoader` inherits from it to reuse the
parsing, and has to pass a path that is not a file. Supporting JSON Lines would need two more
subclasses.

Keep these three classes as they are, and add a composed design next to them in
`exercises/exercise_source_and_parser/starter.py`:

- `FileSource(path)` and `ObjectStoreSource(store, key)`: each has one method, `read_text()`,
  which returns the whole text.
- `parse_csv(text)` and `parse_json_lines(text)`: functions that turn a text into a list of
  records (dictionaries). JSON Lines ignores blank lines.
- `RecordLoader(source, parse)`: `load()` reads the source once and returns `parse(text)`.
- `parse` can be any function with that signature, not only the two you write.
- All four combinations of source and format work without a new class. For CSV data, the new
  loader returns exactly the records of the original loaders.

Expected behavior:

```python
store = ObjectStore()
store.put("orders.jsonl", '{"id": "1"}\n\n{"id": "2"}\n')
loader = RecordLoader(ObjectStoreSource(store, "orders.jsonl"), parse_json_lines)
loader.load()           # [{'id': '1'}, {'id': '2'}]: the blank line is ignored
store.gets              # 1: one download per load
```

Hint: both sources need only one method, `read_text`. Once `load` hands the source's text to the
stored parser, every format is just a function.

## Solution

The `solutions/` folder holds the correction shown in the episode. Try the exercise first: the
solution is there to compare your reasoning, not to replace it.
