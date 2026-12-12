# The same project, started with uv.
uv init --bare                  # writes pyproject.toml, nothing else
uv python pin 3.14              # writes .python-version
uv add pandas                   # pyproject.toml, uv.lock and .venv
uv add --group test pytest      # a test dependency, in its own group

# No activation: uv run uses the project's environment.
uv run python -m report         # -> {'north': 160.5, 'south': 80.0, 'west': 99.5}
uv run --group test pytest -q
