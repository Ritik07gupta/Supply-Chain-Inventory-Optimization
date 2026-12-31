USE supply_chain_db;

-- 1. Overall Business KPIs

SELECT
    COUNT(DISTINCT sku) AS total_products,
    ROUND(SUM(revenue_generated), 2) AS total_revenue
FROM supply_chain;


-- 2. Product Category Performance

SELECT
    product_type,
    SUM(revenue_generated) AS total_revenue
FROM supply_chain
GROUP BY product_type;


-- 3. Top 10 Revenue Generating Products

SELECT *
FROM supply_chain
ORDER BY revenue_generated DESC
LIMIT 10;

-- Inventory risk classification--        
SELECT
    sku,
    product_type,
    stock_levels,
    products_sold,
    CASE
        WHEN stock_levels = 0 THEN 'Out of Stock'
        WHEN stock_levels <= 20 THEN 'Low Stock'
        WHEN stock_levels <= 70 THEN 'Normal Stock'
        ELSE 'High Stock'
    END AS inventory_status
FROM supply_chain
ORDER BY stock_levels ASC;

-- Inventory risk summary using CTE --

WITH inventory_analysis AS (
    SELECT
        sku,
        stock_levels,
        revenue_generated,
        CASE
            WHEN stock_levels = 0 THEN 'Out of Stock'
            WHEN stock_levels <= 20 THEN 'Low Stock'
            WHEN stock_levels <= 70 THEN 'Normal Stock'
            ELSE 'High Stock'
        END AS inventory_status
    FROM supply_chain
)

SELECT
    inventory_status,
    COUNT(sku) AS total_products,
    SUM(stock_levels) AS total_stock,
    ROUND(SUM(revenue_generated), 2) AS recorded_revenue
FROM inventory_analysis
GROUP BY inventory_status
ORDER BY total_products DESC;