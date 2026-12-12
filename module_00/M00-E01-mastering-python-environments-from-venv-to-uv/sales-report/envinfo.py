"""Which interpreter is running, and where does it find packages?"""

import importlib.util
import sys
from pathlib import Path

print(sys.executable)                       # -> ...\.venv\Scripts\python.exe
print(sys.prefix != sys.base_prefix)        # -> True

for folder in sys.path:                     # searched in this order by import
    if folder.endswith("site-packages"):
        print(folder)                       # -> ...\.venv\Lib\site-packages

spec = importlib.util.find_spec("pandas")   # where would "import pandas" load from?
print(Path(spec.origin).parent)             # -> ...\.venv\Lib\site-packages\pandas
