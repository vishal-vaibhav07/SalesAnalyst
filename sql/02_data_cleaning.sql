-- ============================================
-- Sales Performance Dashboard
-- Step 2: Data Cleaning
-- ============================================

USE sales_dashboard;

-- 1. Check for NULLs in critical columns
SELECT
    SUM(CASE WHEN order_id     IS NULL THEN 1 ELSE 0 END) AS null_order_id,
    SUM(CASE WHEN order_date   IS NULL THEN 1 ELSE 0 END) AS null_order_date,
    SUM(CASE WHEN sales        IS NULL THEN 1 ELSE 0 END) AS null_sales,
    SUM(CASE WHEN profit       IS NULL THEN 1 ELSE 0 END) AS null_profit,
    SUM(CASE WHEN region       IS NULL THEN 1 ELSE 0 END) AS null_region,
    SUM(CASE WHEN category     IS NULL THEN 1 ELSE 0 END) AS null_category
FROM superstore_sales;

-- 2. Remove duplicate rows (keep lowest row_id)
DELETE s1
FROM superstore_sales s1
INNER JOIN superstore_sales s2
    ON s1.order_id    = s2.order_id
   AND s1.product_id  = s2.product_id
   AND s1.row_id      > s2.row_id;

-- 3. Fix negative sales (data entry errors)
UPDATE superstore_sales
SET sales = ABS(sales)
WHERE sales < 0;

-- 4. Cap discount at 1.0 (100%)
UPDATE superstore_sales
SET discount = 1.0
WHERE discount > 1.0;

-- 5. Standardize region names
UPDATE superstore_sales
SET region = TRIM(UPPER(SUBSTRING(region,1,1))) || LOWER(SUBSTRING(region,2));

-- 6. Add derived columns for reporting
ALTER TABLE superstore_sales
    ADD COLUMN order_year   INT,
    ADD COLUMN order_month  INT,
    ADD COLUMN order_quarter VARCHAR(6),
    ADD COLUMN profit_margin DECIMAL(6,4);

UPDATE superstore_sales SET
    order_year    = YEAR(order_date),
    order_month   = MONTH(order_date),
    order_quarter = CONCAT(YEAR(order_date), '-Q', QUARTER(order_date)),
    profit_margin = CASE WHEN sales > 0 THEN ROUND(profit / sales, 4) ELSE 0 END;

-- 7. Verify cleaned data
SELECT COUNT(*) AS total_rows FROM superstore_sales;
SELECT MIN(order_date), MAX(order_date) FROM superstore_sales;
