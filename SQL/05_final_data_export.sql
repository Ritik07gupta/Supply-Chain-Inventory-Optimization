USE supply_chain_db;

SELECT
    i.*,
    a.abc_category,
    a.cumulative_percentage
FROM vw_inventory_analysis AS i
LEFT JOIN vw_abc_analysis AS a
    ON i.sku = a.sku;