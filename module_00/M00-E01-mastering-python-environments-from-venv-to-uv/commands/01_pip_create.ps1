# Create an environment with the Python found on PATH, then activate it.
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -c "import sys; print(sys.prefix != sys.base_prefix)"   # -> True

# Install the two packages the code imports, then record the environment.
python -m pip install pandas pytest
python -m pip freeze > requirements.txt

# Run the project with the active environment.
python -m report        # -> {'north': 160.5, 'south': 80.0, 'west': 99.5}
python -m pytest -q
