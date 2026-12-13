# The symptom, in a new terminal where no environment is active:
python -m report                # -> ModuleNotFoundError: No module named 'pandas'

# 1. Which interpreter ran? Is it a virtual environment?
Get-Command python | Select-Object -ExpandProperty Source
python -c "import sys; print(sys.prefix != sys.base_prefix)"   # -> False

# 2. Which interpreter does the project use?
uv python find                  # -> ...\.venv\Scripts\python.exe

# 3. Run the command with that interpreter.
uv run python -m report         # -> {'north': 160.5, 'south': 80.0, 'west': 99.5}
