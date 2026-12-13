# M00-E02 — Managing Python dependencies in real projects

Companion files for the episode *Managing Python Dependencies in Real Projects*.
They let you redo the episode's three parts: migrate a venv + pip project to uv, organize
dependencies with dependency groups, and diagnose environment errors. The exercise and its
correction are included.

## What is inside

| Path | What it is |
| --- | --- |
| `sales-report/` | The demonstration project: `report.py` prints the revenue per region of `sales.csv`, `test_report.py` checks it, and `requirements.txt` is the `pip freeze` output the migration starts from. |
| `commands/05_migrate.ps1` | The migration: inspect with `pip list --not-required`, `uv init --bare`, `uv python pin`, `uv add -c requirements.txt`, rebuild from `uv.lock`, verify. |
| `commands/06_groups.ps1` | Installing the right set: a developer's machine, a CI test job, a production image, every group. |
| `commands/07_diagnose.ps1` | `ModuleNotFoundError`: which interpreter runs, and which one the project uses. |
| `commands/08_fixes.ps1` | Running pip through the interpreter, the PowerShell execution policy, skipping activation. |
| `reference/migrated-pyproject.toml` | The `pyproject.toml` the migration wrote in the episode. |
| `data-project/` | The grown project's `pyproject.toml`, with the `test` and `dev` dependency groups, and its `uv.lock`. |
| `solutions/churn-service/` | The exercise correction: `pyproject.toml`, `uv.lock` and the install commands. |

The versions are those of the recording. Yours may be newer.

## Requirements

- Python 3.14 and [uv](https://docs.astral.sh/uv/).
- The commands are written for Windows PowerShell. The uv commands are the same on macOS and
  Linux; activate with `source .venv/bin/activate` instead of `.\.venv\Scripts\Activate.ps1`.

## How to follow along

Type the commands one by one, from the project folder. A comment such as
`# -> {'north': 160.5, 'south': 80.0, 'west': 99.5}` shows what the line prints.

1. **Migration.** Copy `sales-report/` to a new folder and build the starting point the classic
   way: `python -m venv .venv`, activate it, then `python -m pip install -r requirements.txt`.
   Then run the lines of `commands/05_migrate.ps1`, and compare your `pyproject.toml` with
   `reference/migrated-pyproject.toml`.
2. **Dependency groups.** Copy `sales-report/` again, without `requirements.txt`, and add the two
   files of `data-project/`. Run the lines of `commands/06_groups.ps1`, and check after each
   `uv sync` what is installed with `uv pip list`.
3. **Diagnosis.** In the migrated project, open a new terminal with no environment active, and
   run the lines of `commands/07_diagnose.ps1` and `commands/08_fixes.ps1`.

## Exercise: a churn-prediction service

A churn-prediction service lists all its packages in one `requirements.txt`, with a comment on
what each one is for:

```text
# requirements.txt, as the team wrote it
httpx          # the service calls a scoring API
polars         # the service loads customer data
scikit-learn   # the service trains and serves the model
pytest         # runs the tests
pytest-cov     # measures test coverage
ruff           # lints the code
mypy           # checks the types
jupyterlab     # exploration notebooks
matplotlib     # charts drawn in those notebooks only
```

Write:

1. the `pyproject.toml` tables: the runtime dependencies, and the groups `test` and `dev`;
2. the command for a developer's machine: one command installs everything;
3. the commands for the CI test job: the service's dependencies and the tests;
4. the command for the production image: the service's dependencies only;
5. a command that makes the CI job fail when `uv.lock` no longer matches `pyproject.toml`.

Hint: for each package, ask two questions, in order. Does the running service import it? If not,
do the tests need it? And remember that a group can include another group.

The correction is in `solutions/churn-service/`. Package names alone are a complete answer: the
lower bounds there come from the `uv add` commands that built the solution.
