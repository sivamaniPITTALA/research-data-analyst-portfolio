-- Monthly revenue and month-over-month growth
WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', order_date) AS sales_month,
        SUM(units * unit_price) AS revenue,
        COUNT(DISTINCT order_id) AS orders
    FROM orders
    GROUP BY 1
)
SELECT
    sales_month,
    revenue,
    orders,
    LAG(revenue) OVER (ORDER BY sales_month) AS prev_month_revenue,
    ROUND(
        100.0 * (revenue - LAG(revenue) OVER (ORDER BY sales_month))
        / NULLIF(LAG(revenue) OVER (ORDER BY sales_month), 0),
        2
    ) AS mom_growth_pct
FROM monthly_sales
ORDER BY sales_month;

-- Top 5 customers by lifetime revenue per region
SELECT region, customer_id, total_spend
FROM (
    SELECT
        region,
        customer_id,
        SUM(units * unit_price) AS total_spend,
        DENSE_RANK() OVER (PARTITION BY region ORDER BY SUM(units * unit_price) DESC) AS rnk
    FROM orders
    GROUP BY region, customer_id
) ranked
WHERE rnk <= 5;
