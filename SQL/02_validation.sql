USE supply_chain_db;

-- 1. Verify imported records

SELECT COUNT(*) AS total_records
FROM supply_chain;

SELECT *
FROM supply_chain
LIMIT 10;


-- 2. Check duplicate products

SELECT sku, COUNT(*) AS duplicate_count
FROM supply_chain
GROUP BY sku
HAVING COUNT(*) > 1;


-- 3. Check missing values

SELECT
    COUNT(*) - COUNT(sku) AS missing_sku,
    COUNT(*) - COUNT(product_type) AS missing_product,
    COUNT(*) - COUNT(price) AS missing_price,
    COUNT(*) - COUNT(stock_levels) AS missing_stock,
    COUNT(*) - COUNT(revenue_generated) AS missing_revenue,
    COUNT(*) - COUNT(supplier_name) AS missing_supplier,
    COUNT(*) - COUNT(shipping_costs) AS missing_shipping_cost,
    COUNT(*) - COUNT(defect_rates) AS missing_defect_rate
FROM supply_chain;


-- 4. Validate numerical data

SELECT *
FROM supply_chain
WHERE price < 0
   OR stock_levels < 0
   OR products_sold < 0
   OR revenue_generated < 0
   OR shipping_costs < 0
   OR manufacturing_costs < 0
   OR defect_rates < 0;