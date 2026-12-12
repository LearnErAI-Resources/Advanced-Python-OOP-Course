# M00-E01 — Python environments: from venv to uv

Companion files for the episode *Mastering Python Environments: From venv to uv*.
They let you rebuild the small demonstration project of the episode in both ways:
with `venv` + `pip`, and with `uv`.

## What is inside

| Path | What it is |
| --- | --- |
| `sales-report/` | The demonstration project: `report.py` prints the revenue per region of `sales.csv`, `test_report.py` checks it, `envinfo.py` shows which interpreter runs and where it finds packages. |
| `commands/01_pip_create.ps1` | Classic workflow: create and activate `.venv`, install pandas and pytest, record them with `pip freeze`, run the project. |
| `commands/02_pip_reproduce.ps1` | Classic workflow on another machine: rebuild the environment from `requirements.txt`. |
| `commands/03_uv_create.ps1` | The same project with uv: `uv init --bare`, `uv python pin`, `uv add`, `uv run`. |
| `commands/04_uv_reproduce.ps1` | uv on another machine: `uv sync --locked` from `pyproject.toml`, `uv.lock` and `.python-version`. |
| `reference/requirements.txt` | The file `pip freeze` wrote in the episode (Windows, at recording time). |
| `reference/pyproject.toml` | The file the uv commands wrote in the episode. |

The `reference/` files are there to compare with what you get. Your own versions may be newer.

## Requirements

- Python 3.14 and [uv](https://docs.astral.sh/uv/).
- The commands are written for Windows PowerShell. On macOS and Linux, the uv commands are the
  same; for the classic workflow, activate with `source .venv/bin/activate` instead of
  `.\.venv\Scripts\Activate.ps1`.

## How to follow along

Type the commands one by one, from the project folder. A comment such as
`# -> {'north': 160.5, 'south': 80.0, 'west': 99.5}` shows what the line prints.

1. **Classic workflow.** Copy `sales-report/` to a new folder, open a terminal in it, and run the
   lines of `commands/01_pip_create.ps1`. Then, in a fresh copy that holds the `requirements.txt`
   you produced, run `commands/02_pip_reproduce.ps1`.
2. **uv workflow.** Copy `sales-report/` again to a new folder and run the lines of
   `commands/03_uv_create.ps1`. Then, in a fresh copy that holds the
   `pyproject.toml`, `uv.lock` and `.python-version` that uv created (but no `.venv`), run
   `commands/04_uv_reproduce.ps1`.
3. Run `python -m envinfo` (or `uv run python -m envinfo`) in each environment, and compare where
   the interpreter and the packages come from.
