# Which pip, for which Python? Run pip through the interpreter.
.\.venv\Scripts\python.exe -m pip --version   # -> ...\.venv\Lib\site-packages\pip (python 3.14)

# PowerShell refuses Activate.ps1? Allow local scripts, for your user only.
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Or skip activation: call the environment's python, or use uv run.
.\.venv\Scripts\python.exe -m report          # -> {'north': 160.5, 'south': 80.0, 'west': 99.5}
