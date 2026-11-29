# Retail Performance: SQL analysis

An SQLite query pack for product, regional, discount, loss, and monthly sales performance. The source is reduced to nine analysis fields: it excludes customer names, customer IDs, addresses, and product names. The SQL preserves repeated order IDs because each row is a product line.

## Run

```bash
python download_data.py
python run_queries.py
```

Requires Python and pandas; SQLite is included with Python. Query outputs are written to `results/`.

## Source

Uses the cleaned Tableau Sample Superstore file from the [companion Excel analysis](https://github.com/kavinkishan123-prog/retail-sales-profitability-analysis/tree/codex/retail-sales-analysis-complete), pinned to its published commit for repeatable downloads. The analysis reconciles to **9,994 lines, 5,009 orders, $2,297,200 sales, and $286,397 profit**; the query outputs identify loss-making sub-categories and discount bands. See that project's methodology for original source, data handling, and limitations. This describes a fictional US retailer; discount results are associations, not causal effects.
