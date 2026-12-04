"""Readable, notebook-style exploration; run with: python notebooks/01_exploration.py"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.analysis import abc_customers, load_clean, monthly_kpis, top_products

df = load_clean()
print("Rows / columns:", df.shape)
print("Period:", df["InvoiceDate"].min(), "->", df["InvoiceDate"].max())
print("\nMonthly KPIs\n", monthly_kpis(df).to_string(index=False))
print("\nTop products\n", top_products(df).to_string(index=False))
print("\nABC customers\n", abc_customers(df).head(15).to_string(index=False))
