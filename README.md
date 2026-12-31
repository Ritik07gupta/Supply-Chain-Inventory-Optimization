# Supply Chain & Inventory Optimization Dashboard

**SQL | MySQL | Power BI | DAX | Power Query | Business Intelligence**

An end-to-end portfolio project that transforms supply chain data into an interactive Power BI report for inventory monitoring, revenue analysis, supplier evaluation, and logistics decision support.

## Project overview

Supply chain teams need to balance stock availability, product importance, supplier quality, and shipping costs. This project uses SQL to validate and analyze SKU-level data and Power BI to communicate business insights through three interactive report pages.

The focus is on identifying products that need stock review, comparing supplier performance, and helping stakeholders prioritize operational decisions.

## Key business questions

- Which product categories and suppliers contribute the most recorded revenue?
- Which SKUs have low stock, no stock, or high stock?
- Which revenue-important products should receive priority inventory review?
- How do suppliers compare on lead time and defect rates?
- Which transportation modes and carriers have higher shipping times or costs?
- How are product inspection results distributed?

## Dashboard preview

### 1. Executive Overview

Business KPIs, recorded revenue by category and supplier, ABC revenue distribution, and stock status.

<!-- Add screenshots/Executive_Overview.png to the repository, then remove the comment markers around the line below. -->
<!-- ![Executive Overview](screenshots/Executive_Overview.png) -->

### 2. Inventory & Risk

Retail stock value, stock review indicators, low-stock and out-of-stock SKUs, ABC analysis, and a detailed SKU action table with conditional formatting.

<!-- ![Inventory & Risk](screenshots/Inventory_Risk.png) -->

### 3. Supplier & Logistics

Shipping costs, average shipping and lead times, supplier defect rates, inspection results, and supplier comparisons.

<!-- ![Supplier & Logistics](screenshots/Supplier_Logistics.png) -->

The report includes dropdown slicers, interactive visual filtering, page navigation, clear-slicers buttons, KPI cards, data labels, and conditional formatting.

## Data and technical workflow

| Component | Purpose |
|---|---|
| MySQL / MySQL Workbench | Database creation, CSV import, validation, exploratory analysis, advanced queries, and reusable SQL views |
| SQL | Joins, CTEs, aggregate functions, CASE expressions, subqueries, and window functions |
| Power Query | CSV import, column type assignment, and final transformation |
| DAX | Dynamic business KPIs, inventory review indicators, inspection metrics, and supplier analysis |
| Power BI Desktop | Interactive visualization, report navigation, and decision support |

```mermaid
flowchart LR
    A[Raw supply chain CSV] --> B[MySQL database]
    B --> C[SQL validation and analysis]
    C --> D[SQL views and JOIN]
    D --> E[Processed CSV]
    E --> F[Power Query and DAX]
    F --> G[Three-page Power BI report]
```

The Power BI model uses a static CSV export derived from SQL, rather than a direct live MySQL connection. The final report uses 100 unique SKU records and 29 processed columns, with 21 DAX measures in the generated semantic model.

## Key findings

The following figures represent the complete, unfiltered dataset.

| Metric | Result |
|---|---:|
| Recorded revenue | 577,604.82 |
| Products sold | 46,099 units |
| Unique SKUs | 100 |
| Stock on hand | 4,777 units |
| Suppliers | 5 |
| Estimated retail stock value | 243,857.47 |
| SKUs flagged for inventory review | 27 (27%) |
| Low-stock SKUs | 26 |
| Out-of-stock SKUs | 1 |
| High-stock SKUs | 27 |
| Average defect rate | 2.28% |
| Total recorded shipping cost | 554.81 |
| Average shipping time | 5.75 |
| Average lead time | 17.08 |
| Inspection pass / fail / pending | 23% / 36% / 41% |

### Business recommendations

- **Inventory review:** Investigate the 27 SKUs with stock levels of 20 units or fewer, prioritizing the out-of-stock item and high-revenue products with low stock.
- **Stock allocation:** Review the 27 high-stock SKUs against future demand and inventory holding costs before deciding on transfers, promotions, or purchasing changes.
- **Revenue importance:** Use ABC classification to focus management attention on products contributing the largest share of recorded revenue.
- **Supplier quality:** Compare defect rates and lead times before making procurement decisions, and investigate suppliers with relatively high defect rates.
- **Inspection follow-up:** Review the 36 failed and 41 pending inspection records before making conclusions about overall quality or product release.
- **Logistics:** Compare shipping time and cost across modes and carriers, then investigate opportunities to balance speed and cost.

## Inventory classification

The report applies transparent, illustrative thresholds to classify stock status.

| Stock units | Classification |
|---:|---|
| 0 | Out of Stock |
| 1–20 | Low Stock |
| 21–70 | Normal Stock |
| 71 or more | High Stock |

ABC classification is based on cumulative recorded revenue, using the 80% and 95% thresholds. These classes are calculated globally in SQL and retained in the dashboard when filters are applied.

## Repository structure

```text
Supply-Chain-Inventory-Optimization/
├── sql/
│   ├── 00_database_setup.sql
│   ├── 01_supply_chain_analysis.sql
│   ├── 02_validation.sql
│   ├── 03_advance_analysis.sql
│   ├── 04_powerbi_view.sql
│   └── 05_final_data_export.sql
├── dataset/
│   ├── supply_chain_data.csv
│   └── supply_chain_final.csv
├── dashboard/
│   └── Supply_Chain_Inventory_Optimization_Final.pbix
├── screenshots/
│   ├── Executive_Overview.png
│   ├── Inventory_Risk.png
│   └── Supplier_Logistics.png
└── README.md
```

## How to run locally

1. Clone or download the repository.
2. Open MySQL Workbench, connect to a local MySQL server, and create the `supply_chain_db` database and `supply_chain` table using the setup SQL. Import the original CSV, mapping the source fields to the SQL columns.
3. Run the validation script and verify that there are 100 unique SKUs. Run the exploratory and advanced analysis scripts, then create the SQL views.
4. Run the final export query, and export the result as `supply_chain_final.csv`.
5. Open the final PBIX file in Power BI Desktop. Its imported dataset should be available without connecting to a MySQL server.
6. Use the slicers, navigation buttons, charts, and clear-slicers controls to explore the report. To update the data model, update the Power Query source or embedded data as necessary.

The SQL files are grouped by purpose; run validation before interpreting analytical results. If the setup script does not contain the full table definition, create the 24-column source table before importing the data.

## Data source and limitations

Dataset: [Supply Chain Analysis — Kaggle](https://www.kaggle.com/datasets/harshsingh2209/supply-chain-analysis). The original CSV contains 100 records and 24 columns; the SQL-processed version contains 29 columns. The original data remains subject to its source terms. Redistribute the CSV and embedded PBIX data only if permitted.

- The dataset is a small, undated snapshot, not a real-time production database. It does not establish historical trends or support reliable demand forecasting.
- Currency and time units are not explicitly confirmed in the source; financial figures are shown without a currency symbol and times without an assumed unit.
- Inventory review thresholds are illustrative rules, not validated reorder points, stockout probabilities, or proof of excess inventory.
- Retail stock value is estimated as listed price multiplied by stock units, not accounting inventory cost.
- Supplier defect metrics are unweighted averages at SKU level; the inspection pass rate includes pending inspections in the denominator.
- No promised delivery dates are available, so on-time delivery rates are not calculated.

## Report access

Open the Power BI report locally using the PBIX file in the dashboard folder. A public interactive Power BI link has not yet been published and will be added only after deployment and testing.

## Author

**Ritik Gupta** — B.Tech, Artificial Intelligence & Data Science (2023–2027)

[GitHub profile](https://github.com/Ritik07gupta)

*Portfolio project demonstrating SQL analysis, data validation, Power BI, DAX, business intelligence, and inventory decision support.*
