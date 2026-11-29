"""Load a privacy-minimized retail table into SQLite and run queries.sql."""
import json
import re
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent


def main():
    source = pd.read_csv(ROOT / "data" / "retail_sample.csv")
    keep = ["Order ID", "Order Date", "Region", "Category", "Sub-Category", "Sales", "Profit", "Discount", "Discount Band"]
    missing = set(keep) - set(source.columns)
    if missing:
        raise ValueError(f"Missing expected source fields: {sorted(missing)}")
    data = source[keep].rename(columns={
        "Order ID": "order_id", "Order Date": "order_date", "Region": "region",
        "Category": "category", "Sub-Category": "sub_category", "Sales": "sales",
        "Profit": "profit", "Discount": "discount", "Discount Band": "discount_band",
    })
    con = sqlite3.connect(":memory:")
    data.to_sql("order_lines", con, index=False, if_exists="replace")
    sql = (ROOT / "queries.sql").read_text(encoding="utf-8")
    queries = {}
    for match in re.finditer(r"--\s*name:\s*([a-z_]+)\s*\n(.*?);", sql, flags=re.S):
        queries[match.group(1)] = match.group(2).strip()
    out = ROOT / "results"; out.mkdir(exist_ok=True)
    result = {}
    for name, statement in queries.items():
        frame = pd.read_sql_query(statement, con)
        frame.to_csv(out / f"{name}.csv", index=False)
        result[name] = frame.to_dict(orient="records")
    (out / "sql_results.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result["kpis"][0], indent=2))
    con.close()


if __name__ == "__main__":
    main()
