# 1. Inspect: which packages did the project ask for directly?
.\.venv\Scripts\Activate.ps1
python -m pip list --not-required
deactivate

# 2-4. Create pyproject.toml, pin Python, declare the direct dependencies
#      at the versions already in use (requirements.txt as constraints).
uv init --bare
uv python pin 3.14
uv add pandas -c requirements.txt
uv add --group test pytest -c requirements.txt

# 5-6. uv.lock now exists: rebuild the environment from it alone.
Remove-Item -Recurse -Force .venv
uv sync --locked --group test

# 7. Verify.
uv run python -m report         # -> {'north': 160.5, 'south': 80.0, 'west': 99.5}
uv run --group test pytest -q
uv tree
