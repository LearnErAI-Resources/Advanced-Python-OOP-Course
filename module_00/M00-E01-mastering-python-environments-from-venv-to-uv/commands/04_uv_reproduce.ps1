# Another machine: pyproject.toml, uv.lock and .python-version arrive, not .venv.
uv sync --locked --group test   # the exact versions of uv.lock
uv run python -m report         # -> {'north': 160.5, 'south': 80.0, 'west': 99.5}
uv run --group test pytest -q
