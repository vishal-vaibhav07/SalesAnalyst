-- ============================================
-- Sales Performance Dashboard
-- Step 1: Create Tables
-- ============================================

CREATE DATABASE IF NOT EXISTS sales_dashboard;
USE sales_dashboard;

DROP TABLE IF EXISTS superstore_sales;

CREATE TABLE superstore_sales (
    row_id          INT PRIMARY KEY,
    order_id        VARCHAR(20),
    order_date      DATE,
    ship_date       DATE,
    ship_mode       VARCHAR(30),
    customer_id     VARCHAR(20),
    customer_name   VARCHAR(100),
    segment         VARCHAR(30),       -- Consumer, Corporate, Home Office
    country         VARCHAR(50),
    city            VARCHAR(50),
    state           VARCHAR(50),
    postal_code     VARCHAR(10),
    region          VARCHAR(20),       -- East, West, Central, South
    product_id      VARCHAR(20),
    category        VARCHAR(30),       -- Furniture, Office Supplies, Technology
    sub_category    VARCHAR(30),
    product_name    VARCHAR(200),
    sales           DECIMAL(10,2),
    quantity        INT,
    discount        DECIMAL(4,2),
    profit          DECIMAL(10,2)
);

-- Load data from CSV (update path as needed)
-- LOAD DATA INFILE '/path/to/superstore.csv'
-- INTO TABLE superstore_sales
-- FIELDS TERMINATED BY ','
-- ENCLOSED BY '"'
-- LINES TERMINATED BY '\n'
-- IGNORE 1 ROWS;
