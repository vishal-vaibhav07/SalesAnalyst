-- ============================================
-- Sales Performance Dashboard
-- Step 3: KPI Queries (Power BI / Excel ready)
-- ============================================

USE sales_dashboard;

-- ─────────────────────────────────────────
-- KPI 1: Total Sales & Profit Overview
-- ─────────────────────────────────────────
SELECT
    COUNT(DISTINCT order_id)            AS total_orders,
    SUM(quantity)                       AS total_units_sold,
    ROUND(SUM(sales), 2)                AS total_sales,
    ROUND(SUM(profit), 2)               AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct,
    ROUND(AVG(discount) * 100, 2)       AS avg_discount_pct
FROM superstore_sales;


-- ─────────────────────────────────────────
-- KPI 2: Profit by Region
-- ─────────────────────────────────────────
SELECT
    region,
    ROUND(SUM(sales), 2)                        AS total_sales,
    ROUND(SUM(profit), 2)                       AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)    AS profit_margin_pct,
    COUNT(DISTINCT order_id)                    AS total_orders
FROM superstore_sales
GROUP BY region
ORDER BY total_profit DESC;


-- ─────────────────────────────────────────
-- KPI 3: Top 10 Products by Revenue
-- ─────────────────────────────────────────
SELECT
    product_name,
    category,
    sub_category,
    ROUND(SUM(sales), 2)    AS total_sales,
    ROUND(SUM(profit), 2)   AS total_profit,
    SUM(quantity)           AS units_sold
FROM superstore_sales
GROUP BY product_name, category, sub_category
ORDER BY total_sales DESC
LIMIT 10;


-- ─────────────────────────────────────────
-- KPI 4: Monthly Revenue Trends
-- ─────────────────────────────────────────
SELECT
    order_year,
    order_month,
    DATE_FORMAT(order_date, '%Y-%m')        AS year_month,
    ROUND(SUM(sales), 2)                    AS monthly_sales,
    ROUND(SUM(profit), 2)                   AS monthly_profit,
    COUNT(DISTINCT order_id)                AS monthly_orders,
    -- Month-over-month growth
    ROUND(
        (SUM(sales) - LAG(SUM(sales)) OVER (ORDER BY order_year, order_month))
        / LAG(SUM(sales)) OVER (ORDER BY order_year, order_month) * 100
    , 2) AS mom_growth_pct
FROM superstore_sales
GROUP BY order_year, order_month, year_month
ORDER BY order_year, order_month;


-- ─────────────────────────────────────────
-- KPI 5: Category-wise Performance
-- ─────────────────────────────────────────
SELECT
    category,
    sub_category,
    ROUND(SUM(sales), 2)                        AS total_sales,
    ROUND(SUM(profit), 2)                       AS total_profit,
    SUM(quantity)                               AS total_units,
    ROUND(SUM(profit) / SUM(sales) * 100, 2)    AS profit_margin_pct,
    ROUND(AVG(discount) * 100, 2)               AS avg_discount_pct
FROM superstore_sales
GROUP BY category, sub_category
ORDER BY category, total_sales DESC;


-- ─────────────────────────────────────────
-- KPI 6: Customer Segment Analysis
-- ─────────────────────────────────────────
SELECT
    segment,
    COUNT(DISTINCT customer_id)             AS unique_customers,
    COUNT(DISTINCT order_id)                AS total_orders,
    ROUND(SUM(sales), 2)                    AS total_sales,
    ROUND(SUM(profit), 2)                   AS total_profit,
    ROUND(SUM(sales) / COUNT(DISTINCT order_id), 2) AS avg_order_value
FROM superstore_sales
GROUP BY segment
ORDER BY total_sales DESC;


-- ─────────────────────────────────────────
-- KPI 7: Quarterly Sales Trend
-- ─────────────────────────────────────────
SELECT
    order_quarter,
    ROUND(SUM(sales), 2)    AS quarterly_sales,
    ROUND(SUM(profit), 2)   AS quarterly_profit,
    COUNT(DISTINCT order_id) AS orders
FROM superstore_sales
GROUP BY order_quarter
ORDER BY order_quarter;


-- ─────────────────────────────────────────
-- KPI 8: Loss-making Products (Risk Analysis)
-- ─────────────────────────────────────────
SELECT
    product_name,
    category,
    sub_category,
    ROUND(SUM(sales), 2)    AS total_sales,
    ROUND(SUM(profit), 2)   AS total_profit,
    ROUND(AVG(discount)*100,2) AS avg_discount_pct
FROM superstore_sales
GROUP BY product_name, category, sub_category
HAVING total_profit < 0
ORDER BY total_profit ASC
LIMIT 10;
