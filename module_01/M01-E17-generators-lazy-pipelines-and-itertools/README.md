# M01-E17 — Generators, lazy pipelines and itertools

Companion files for the episode *Generators, Lazy Pipelines and `itertools`*: the four example
scripts shown on screen, the two exercises with the code to start from, and their corrections.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/backoff_generator.py` | The backoff schedule of the previous episode: a generator `__iter__` replaces the iterator class. |
| `examples/ex04_generators.py` | When a generator's code runs, step by step; `yield from`; a generator expression. |
| `examples/ex05_pipeline.py` | A pipeline of generators that reads one row at a time, even from a source that never ends. |
| `examples/ex06_itertools.py` | `islice`, `chain`, `groupby` (and its trap) and `batched`. |
| `exercises/*/starter.py` | The code each exercise starts from. |
| `solutions/*/solution.py` | The corrections shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library. `itertools.batched` exists since Python
3.12, and its `strict` parameter since Python 3.13.

## How to follow along

Run an example from the `examples` folder, for example `python ex04_generators.py`. A comment
such as `# -> [3, 4, 5]` shows what the line prints.

## Pause and predict

The two questions of the episode. Predict each answer before you read it.

1. You call `rows()`. When does the `print` run?

   ```python
   def rows():
       print("start")
       for i in range(3):
           yield i
   ```

2. How many groups does `groupby(["a", "b", "a"])` produce?

Answers:

1. At the first `next()`, not at the call. Calling `rows()` only creates the generator; the first
   `next()` runs the body from the top, up to the first `yield`.
2. Three: groups break at every change of key. To get two groups, sort the list first, or count
   with a dictionary.

## Exercise 1 — A read, validate, transform pipeline (intermediate)

An ingestion pipeline reads order lines from a CSV export, rejects the invalid rows and
normalizes the valid ones. Files are too large for lists, and one bad row must not stop the
stream. Rewrite `exercises/exercise_1_pipeline/starter.py` so that every function is lazy:

- `read_rows(lines)` yields one dict per CSV row; the first line is the header.
- `validate(rows, *, on_reject)` yields the valid rows and calls `on_reject(row, reason)` for each
  invalid one. Reasons: `"missing id"` (empty or blank id), `"invalid amount"` (not a number) and
  `"negative amount"`.
- `transform(rows)` yields new dicts: the id stripped, `amount` a `float`, `country` stripped and
  upper-case. The input rows are not changed.
- `run_pipeline(lines, *, on_reject)` composes the three stages. Calling it reads nothing; the
  first valid row reads only the lines it needs.

Sample, after the header `id,amount,country`: `o1,12.5,fr` comes out with the amount `12.5` and the
country `FR`; a blank id, the amount `abc` and the amount `-1` are rejected; ` o5 ,3, es ` comes out
as `o5` and `ES`.

Hint: replace each `append` with `yield` and drop the lists. To leave the input rows unchanged,
build each new dict with `{**row, ...}` instead of assigning into the row.

## Exercise 2 — A document chunker for a RAG index (applied)

Before documents are embedded for a question-answering index, they are split into overlapping
chunks of words: the overlap keeps a sentence that straddles a boundary retrievable. The `Chunk`
class is given and does not change. Fix `exercises/exercise_2_chunker/starter.py` so that:

- `chunk_document(doc_id, text, *, max_words, overlap)` yields chunks of at most `max_words` words;
  consecutive chunks share `overlap` words.
- Each `Chunk` gets `doc_id`, its `index` from 0, the position of its first word, and its words
  joined by single spaces.
- `max_words >= 1` and `0 <= overlap < max_words`, otherwise `ValueError`.
- The last chunk ends at the last word and may be shorter; no chunk lies entirely inside the
  previous one. A text with no words yields no chunk.
- `chunk_corpus(documents, *, max_words, overlap)` takes `(doc_id, text)` pairs; indexes restart at
  0 for each document, and a document is read only when its chunks are requested.

Example: ten words `w0` to `w9`, `max_words=4`, `overlap=1` give three chunks, starting at words 0,
3 and 6; the last one ends on `w9`.

Hint: the chunk starts are `range(0, len(words), max_words - overlap)`; stop right after the
chunk that reaches the last word. For `chunk_corpus`, think of `yield from`. And ask yourself when
your check of the settings actually runs.

## Solutions

The `solutions/` folder holds the corrections shown in the episode, one folder per exercise. Try
each exercise first: the solutions are there to compare your reasoning, not to replace it.
