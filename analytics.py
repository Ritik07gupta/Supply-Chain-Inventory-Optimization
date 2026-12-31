"""Reproduce the original Power BI model's SKU-level calculations."""
from pathlib import Path
import pandas as pd

def load_data(path=None):
    df = pd.read_csv(path or Path(__file__).with_name("supply_chain_final.csv"))
    if df["sku"].duplicated().any():
        raise ValueError("Expected one record per SKU.")
    df["product_type"] = df["product_type"].str.title()
    return df

def metrics(df):
    n = df.sku.nunique()
    review = df[df.inventory_action.eq("Review Required")]
    out = {
        "Total Revenue": df.revenue_generated.sum(),
        "Total Products Sold": df.products_sold.sum(),
        "Total SKUs": n,
        "Total Stock": df.stock_levels.sum(),
        "Total Suppliers": df.supplier_name.nunique(),
        "Average Defect Rate": df.defect_rates.mean()/100,
        "Stock Retail Value": df.stock_retail_value.sum(),
        "Low Stock SKUs": df.loc[df.inventory_status.eq("Low Stock"),"sku"].nunique(),
        "Out of Stock SKUs": df.loc[df.inventory_status.eq("Out of Stock"),"sku"].nunique(),
        "At Risk SKUs": review.sku.nunique(),
        "Inventory Risk Percentage": review.sku.nunique()/n if n else 0,
        "Total Shipping Cost": df.shipping_costs.sum(),
        "Average Shipping Time": df.shipping_times.mean(),
        "Average Lead Time": df.lead_time.mean(),
        "Inspection Pass Rate": df.inspection_results.eq("Pass").mean() if n else 0,
        "High Stock SKUs": df.loc[df.inventory_status.eq("High Stock"),"sku"].nunique(),
        "Revenue of Review SKUs": review.revenue_generated.sum(),
        "Average Shipping Cost": df.shipping_costs.mean(),
        "Total Production": df.production_volumes.sum(),
        "Average Manufacturing Lead Time": df.manufacturing_lead_time.mean(),
        "ABC A Revenue": df.loc[df.abc_category.eq("A"),"revenue_generated"].sum(),
    }
    return out

def grouped(df, dimension, measure):
    return pd.DataFrame([(name, metrics(g)[measure]) for name,g in df.groupby(dimension,sort=True)],
                       columns=[dimension,"value"])

def filter_data(df, filters):
    for field, values in filters.items():
        if values:
            df = df[df[field].isin(values)]
    return df
