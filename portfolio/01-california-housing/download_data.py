"""Download the California Housing sample used for this analysis."""
from pathlib import Path
from urllib.request import urlretrieve

URL = "https://raw.githubusercontent.com/ageron/handson-ml/b7051594afbb1d835f5e031af8664c4363878050/datasets/housing/housing.csv"
DEST = Path(__file__).resolve().parent / "data" / "housing.csv"
DEST.parent.mkdir(parents=True, exist_ok=True)
urlretrieve(URL, DEST)
print(f"Saved {DEST}")
