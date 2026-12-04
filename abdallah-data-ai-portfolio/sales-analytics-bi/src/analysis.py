"""Business KPIs and customer ABC segmentation."""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

def load_clean(path: Path = Path("data/processed/clean_transactions.csv")) -> pd.DataFrame:
    """Load the prepared CSV and restore date types."""
    if not path.exists():
        raise FileNotFoundError(f"{path} not found; run src/prepare_data.py first")
    df = pd.read_csv(path, parse_dates=["InvoiceDate"])
    return df

def monthly_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate revenue, orders, customers, units and average order value by month."""
    required = {"Month", "Revenue", "InvoiceNo", "CustomerID", "Quantity"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    result = df.groupby("Month", as_index=False).agg(
        revenue=("Revenue", "sum"), orders=("InvoiceNo", "nunique"),
        customers=("CustomerID", "nunique"), units=("Quantity", "sum")
    )
    result["average_order_value"] = (result["revenue"] / result["orders"]).round(2)
    return result.sort_values("Month").reset_index(drop=True)

def top_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """Return the top products by revenue, retaining units and order count."""
    result = df.groupby(["StockCode", "Description"], as_index=False).agg(
        revenue=("Revenue", "sum"), units=("Quantity", "sum"), orders=("InvoiceNo", "nunique")
    )
    return result.sort_values("revenue", ascending=False).head(n).reset_index(drop=True)

def abc_customers(df: pd.DataFrame) -> pd.DataFrame:
    """Classify customers by cumulative revenue: A <=80%, B <=95%, C >95%.

    Customer-level ABC is chosen because CustomerID exists and it turns a sales
    dashboard into an actionable retention/prioritization view; product ABC can
    be added with the same method when assortment decisions are required.
    """
    result = df.groupby("CustomerID", as_index=False).agg(
        revenue=("Revenue", "sum"), orders=("InvoiceNo", "nunique"), units=("Quantity", "sum")
    ).sort_values("revenue", ascending=False)
    total = result["revenue"].sum()
    result["cumulative_revenue_pct"] = (result["revenue"].cumsum() / total * 100).round(2)
    result["segment"] = np.select(
        [result["cumulative_revenue_pct"] <= 80, result["cumulative_revenue_pct"] <= 95],
        ["A", "B"], default="C"
    )
    return result.reset_index(drop=True)

def export_reports(df: pd.DataFrame, output: Path = Path("data/processed")) -> None:
    """Write analysis tables as CSV artifacts (ignored by git)."""
    output.mkdir(parents=True, exist_ok=True)
    monthly_kpis(df).to_csv(output / "monthly_kpis.csv", index=False)
    top_products(df).to_csv(output / "top_products.csv", index=False)
    abc_customers(df).to_csv(output / "abc_customers.csv", index=False)

if __name__ == "__main__":
    data = load_clean()
    export_reports(data)
    print("Analysis exports written to data/processed/")
