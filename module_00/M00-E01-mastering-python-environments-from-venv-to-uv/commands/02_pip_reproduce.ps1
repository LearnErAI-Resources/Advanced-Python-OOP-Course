# Another machine: the project's files arrive without .venv.
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

# The same versions, and the same result.
python -m report        # -> {'north': 160.5, 'south': 80.0, 'west': 99.5}
python -m envinfo
deactivate
