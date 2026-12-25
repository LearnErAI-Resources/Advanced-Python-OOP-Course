# M02-E15 — ExitStack, borrowed resources and an atomic file sink

Companion files for the episode *ExitStack, Borrowed Resources and an Atomic File Sink*: the
five example scripts shown on screen.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex08_closing_and_suppress.py` | `closing()` for a generator that holds a file; `suppress()` for an expected error. |
| `examples/ex09_exit_stack_sources.py` | `ExitStack`: resources known only at run time, released in reverse; `pop_all` for all or nothing. |
| `examples/ex10_owned_or_borrowed.py` | Close what you open, never what you are given; `nullcontext` for a borrowed stream. |
| `examples/ex11_file_sink_naive.py` | Anti-pattern: a sink that writes straight to the target leaves a partial file. |
| `examples/ex12_atomic_file_sink.py` | A sink that replaces the target with `os.replace` only when the whole export succeeded. |

## Requirements

Python 3.14. The scripts use only the standard library. Those that write files do so in
temporary folders that they remove themselves.

## How to follow along

Run an example from the `examples` folder, for example `python ex12_atomic_file_sink.py`. A
comment such as `# -> True` shows what the line prints.
