"""Download the Titanic sample table from the seaborn-data project."""
from pathlib import Path
from urllib.request import urlretrieve

URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/71e2436a092d714350de0fc409ca8a8714e7e78f/titanic.csv"
DEST = Path(__file__).resolve().parent / "data" / "titanic.csv"
DEST.parent.mkdir(parents=True, exist_ok=True)
urlretrieve(URL, DEST)
print(f"Saved {DEST}")
