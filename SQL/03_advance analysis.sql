USE supply_chain_db;

-- 8.1 ABC Inventory Classification

WITH revenue_analysis AS (
    SELECT
        sku,
        product_type,
        revenue_generated,
        SUM(revenue_generated) OVER (
            ORDER BY revenue_generated DESC, sku
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ) AS cumulative_revenue,
        SUM(revenue_generated) OVER () AS total_revenue
    FROM supply_chain
),
percentage_analysis AS (
    SELECT *,
        cumulative_revenue * 100.0 /
        NULLIF(total_revenue, 0) AS cumulative_pct
    FROM revenue_analysis
)
SELECT
    sku,
    product_type,
    ROUND(revenue_generated, 2) AS revenue,
    ROUND(cumulative_pct, 2) AS cumulative_percentage,
    CASE
        WHEN cumulative_pct <= 80 THEN 'A'
        WHEN cumulative_pct <= 95 THEN 'B'
        ELSE 'C'
    END AS abc_category
FROM percentage_analysis
ORDER BY revenue_generated DESC, sku;

-- 8.2 Supplier Performance Ranking

WITH supplier_analysis AS (
    SELECT
        supplier_name,
        COUNT(sku) AS total_products,
        AVG(lead_time) AS avg_lead_time,
        AVG(defect_rates) AS avg_defect_rate,
        SUM(revenue_generated) AS total_revenue
    FROM supply_chain
    GROUP BY supplier_name
)
SELECT
    supplier_name,
    total_products,
    ROUND(avg_lead_time, 2) AS avg_lead_time,
    ROUND(avg_defect_rate, 2) AS avg_defect_rate,
    ROUND(total_revenue, 2) AS total_revenue,
    DENSE_RANK() OVER (
        ORDER BY avg_defect_rate ASC
    ) AS quality_rank
FROM supplier_analysis
ORDER BY quality_rank;

-- 8.3 Transportation Performance

SELECT
    transportation_modes,
    COUNT(sku) AS total_products,
    ROUND(SUM(shipping_costs), 2) AS total_shipping_cost,
    ROUND(AVG(shipping_costs), 2) AS avg_shipping_cost,
    ROUND(AVG(shipping_times), 2) AS avg_shipping_time,
    ROUND(SUM(revenue_generated), 2) AS total_revenue
FROM supply_chain
GROUP BY transportation_modes
ORDER BY avg_shipping_cost ASC;

-- 8.4 High-Value Products With Low Stock

SELECT
    sku,
    product_type,
    supplier_name,
    stock_levels,
    products_sold,
    ROUND(revenue_generated, 2) AS revenue,
    lead_time
FROM supply_chain
WHERE stock_levels <= 20
AND revenue_generated > (
    SELECT AVG(revenue_generated)
    FROM supply_chain
)
ORDER BY revenue_generated DESC;

-- 8.5 Manufacturing Quality Analysis

SELECT
    product_type,
    SUM(production_volumes) AS total_production,
    ROUND(AVG(manufacturing_costs), 2)
        AS avg_manufacturing_cost,
    ROUND(AVG(manufacturing_lead_time), 2)
        AS avg_manufacturing_time,
    ROUND(AVG(defect_rates), 2)
        AS avg_defect_rate,
    ROUND(
        SUM(
            CASE
                WHEN inspection_results = 'Pass'
                THEN 1 ELSE 0
            END
        ) * 100.0 / COUNT(*), 2
    ) AS inspection_pass_percentage
FROM supply_chain
GROUP BY product_type
ORDER BY avg_defect_rate ASC;