# Retail Performance: interactive JavaScript dashboard

A no-framework, responsive dashboard with selectable monthly, regional, category, discount-band, and sub-category views. Charts are drawn as SVG in the browser; tooltips expose exact values, losses are highlighted, and the KPI cards come from the same verified analysis summary as the companion Excel project.

## View locally

From this directory, run `python -m http.server 8000`, then open `http://localhost:8000`. The browser loads `data/dashboard_data.json`; opening `index.html` directly may block that local data request.

## Source and interpretation

The aggregate data comes from the [Tableau Sample Superstore analysis](https://github.com/kavinkishan123-prog/retail-sales-profitability-analysis/tree/codex/retail-sales-analysis-complete). Tableau describes Superstore as fictional sample data. Discounts and losses are associated in this sample; this dashboard does not establish cause or describe a real retailer.
