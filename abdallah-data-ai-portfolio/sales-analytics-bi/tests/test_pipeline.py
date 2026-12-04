import pandas as pd
import pytest

from src.prepare_data import clean_transactions
from src.analysis import abc_customers, monthly_kpis, top_products

def sample() -> pd.DataFrame:
    return pd.DataFrame({
        "InvoiceNo": ["1", "1", "2", "C3", "4", "5"],
        "StockCode": ["A", "B", "A", "A", "C", "D"],
        "Description": ["Alpha", "Beta", "Alpha", "Alpha", "Gamma", "Delta"],
        "Quantity": [2, 1, 3, -1, 0, 1],
        "InvoiceDate": ["2011-01-01"] * 6,
        "UnitPrice": [10, 5, 10, 10, 2, 20],
        "CustomerID": [1, 1, 2, 1, 3, None],
        "Country": ["UK"] * 6,
    })

def test_clean_removes_cancelled_invalid_and_unknown_customers():
    cleaned = clean_transactions(sample())
    assert len(cleaned) == 3
    assert cleaned["Revenue"].tolist() == [20.0, 5.0, 30.0]
    assert cleaned["Month"].iloc[0] == "2011-01"

def test_monthly_kpis_and_products():
    cleaned = clean_transactions(sample())
    kpis = monthly_kpis(cleaned).iloc[0]
    assert kpis["revenue"] == 55
    assert kpis["orders"] == 2
    assert kpis["customers"] == 2
    assert kpis["average_order_value"] == 27.5
    assert top_products(cleaned, 1).iloc[0]["StockCode"] == "A"

def test_abc_segments_cover_customers():
    cleaned = clean_transactions(sample())
    result = abc_customers(cleaned)
    assert set(result["segment"]) == {"A", "C"}
    assert result["cumulative_revenue_pct"].iloc[-1] == 100.0

def test_missing_columns_are_rejected():
    with pytest.raises(ValueError, match="Missing required columns"):
        clean_transactions(pd.DataFrame({"InvoiceNo": ["1"]}))
