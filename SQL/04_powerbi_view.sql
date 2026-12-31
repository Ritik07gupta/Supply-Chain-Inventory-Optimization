USE supply_chain_db;

CREATE OR REPLACE VIEW vw_inventory_analysis AS

SELECT
    *,
    ROUND(price * stock_levels, 2)
        AS stock_retail_value,

    CASE
        WHEN stock_levels = 0 THEN 'Out of Stock'
        WHEN stock_levels <= 20 THEN 'Low Stock'
        WHEN stock_levels <= 70 THEN 'Normal Stock'
        ELSE 'High Stock'
    END AS inventory_status,

    CASE
        WHEN stock_levels <= 20 THEN 'Review Required'
        ELSE 'Monitor'
    END AS inventory_action

FROM supply_chain;

-- Create the ABC classification view --

CREATE OR REPLACE VIEW vw_abc_analysis AS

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

        SUM(revenue_generated) OVER ()
            AS total_revenue

    FROM supply_chain
)

SELECT
    sku,
    product_type,
    revenue_generated,

    ROUND(
        cumulative_revenue * 100.0 /
        NULLIF(total_revenue, 0), 2
    ) AS cumulative_percentage,

    CASE
        WHEN cumulative_revenue * 100.0 /
             NULLIF(total_revenue, 0) <= 80 THEN 'A'

        WHEN cumulative_revenue * 100.0 /
             NULLIF(total_revenue, 0) <= 95 THEN 'B'

        ELSE 'C'
    END AS abc_category

FROM revenue_analysis;

-- Create the supplier performance view --

CREATE OR REPLACE VIEW vw_supplier_performance AS

SELECT
    supplier_name,
    COUNT(sku) AS total_products,
    SUM(stock_levels) AS total_stock,
    ROUND(SUM(revenue_generated), 2)
        AS total_revenue,
    ROUND(AVG(lead_time), 2)
        AS avg_lead_time,
    ROUND(AVG(defect_rates), 2)
        AS avg_defect_rate,

    DENSE_RANK() OVER (
        ORDER BY AVG(defect_rates) ASC
    ) AS quality_rank

FROM supply_chain
GROUP BY supplier_name;

-- Create the logistics performance view --

CREATE OR REPLACE VIEW vw_logistics_performance AS

SELECT
    transportation_modes,
    shipping_carriers,
    routes,
    COUNT(sku) AS total_products,
    ROUND(SUM(shipping_costs), 2)
        AS total_shipping_cost,
    ROUND(AVG(shipping_costs), 2)
        AS avg_shipping_cost,
    ROUND(AVG(shipping_times), 2)
        AS avg_shipping_time

FROM supply_chain

GROUP BY
    transportation_modes,
    shipping_carriers,
    routes;
    
    
-- Verify all four views -- 

SHOW FULL TABLES
WHERE Table_type = 'VIEW';

SELECT * FROM vw_inventory_analysis;

SELECT * FROM vw_abc_analysis;

SELECT * FROM vw_supplier_performance;

SELECT * FROM vw_logistics_performance;