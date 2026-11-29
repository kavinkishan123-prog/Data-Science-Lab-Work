-- name: kpis
SELECT COUNT(*) AS order_lines,
       COUNT(DISTINCT order_id) AS distinct_orders,
       ROUND(SUM(sales), 2) AS total_sales,
       ROUND(SUM(profit), 2) AS total_profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS profit_margin_pct,
       ROUND(SUM(sales) / COUNT(DISTINCT order_id), 2) AS average_order_value
FROM order_lines;

-- name: category_profitability
SELECT category,
       ROUND(SUM(sales), 2) AS sales,
       ROUND(SUM(profit), 2) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS margin_pct
FROM order_lines
GROUP BY category
ORDER BY profit DESC;

-- name: regional_profitability
SELECT region,
       ROUND(SUM(sales), 2) AS sales,
       ROUND(SUM(profit), 2) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 2) AS margin_pct
FROM order_lines
GROUP BY region
ORDER BY profit DESC;

-- name: discount_band
SELECT discount_band,
       COUNT(*) AS order_lines,
       ROUND(AVG(discount) * 100, 1) AS average_discount_pct,
       ROUND(SUM(sales), 2) AS sales,
       ROUND(SUM(profit), 2) AS profit
FROM order_lines
GROUP BY discount_band
ORDER BY MIN(discount);

-- name: loss_subcategories
SELECT sub_category,
       COUNT(*) AS order_lines,
       ROUND(SUM(sales), 2) AS sales,
       ROUND(SUM(profit), 2) AS profit
FROM order_lines
GROUP BY sub_category
HAVING SUM(profit) < 0
ORDER BY profit;

-- name: monthly_trend
SELECT substr(order_date, 1, 7) AS order_month,
       ROUND(SUM(sales), 2) AS sales,
       ROUND(SUM(profit), 2) AS profit
FROM order_lines
GROUP BY substr(order_date, 1, 7)
ORDER BY order_month;
