"""Download the cleaned Tableau sample subset from the completed Excel project."""
from pathlib import Path

import pandas as pd

URL = "https://raw.githubusercontent.com/kavinkishan123-prog/retail-sales-profitability-analysis/983e5e36716dbb9836ef46e6418b927f5f9b088a/data/cleaned_data.csv"
DEST = Path(__file__).resolve().parent / "data" / "retail_sample.csv"
DEST.parent.mkdir(parents=True, exist_ok=True)
columns = ["Order ID", "Order Date", "Region", "Category", "Sub-Category", "Sales", "Profit", "Discount", "Discount Band"]
frame = pd.read_csv(URL, usecols=columns)
DEST.parent.mkdir(parents=True, exist_ok=True)
frame.to_csv(DEST, index=False)
print(f"Saved {len(frame):,} privacy-minimized product lines to {DEST}.")
