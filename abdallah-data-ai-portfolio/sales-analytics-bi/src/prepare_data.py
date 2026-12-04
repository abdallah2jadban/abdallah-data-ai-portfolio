"""Download, load and clean the UCI Online Retail dataset."""
from __future__ import annotations

import io
import zipfile
from pathlib import Path
from typing import Final

import pandas as pd
import requests

SOURCE_URL: Final[str] = "https://archive.ics.uci.edu/static/public/352/online+retail.zip"
RAW_DIR: Final[Path] = Path("data/raw")
PROCESSED_DIR: Final[Path] = Path("data/processed")

def download_dataset(destination: Path = RAW_DIR, url: str = SOURCE_URL) -> Path:
    """Download the official UCI zip once and return its local path."""
    destination.mkdir(parents=True, exist_ok=True)
    zip_path = destination / "online-retail.zip"
    if not zip_path.exists():
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        zip_path.write_bytes(response.content)
    return zip_path

def load_raw(zip_path: Path) -> pd.DataFrame:
    """Read the workbook inside the UCI archive without assuming its filename."""
    with zipfile.ZipFile(zip_path) as archive:
        candidates = [n for n in archive.namelist() if n.lower().endswith((".xlsx", ".xls"))]
        if not candidates:
            raise FileNotFoundError("No Excel workbook found in the UCI archive")
        with archive.open(candidates[0]) as stream:
            return pd.read_excel(io.BytesIO(stream.read()))

def clean_transactions(frame: pd.DataFrame) -> pd.DataFrame:
    """Return validated sales lines with cancellations, invalid quantities and prices removed."""
    required = {"InvoiceNo", "StockCode", "Description", "Quantity", "InvoiceDate", "UnitPrice", "CustomerID", "Country"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df = frame.copy()
    df["InvoiceNo"] = df["InvoiceNo"].astype("string").str.strip()
    df["Description"] = df["Description"].astype("string").str.strip()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")
    df["CustomerID"] = pd.to_numeric(df["CustomerID"], errors="coerce").astype("Int64")
    cancelled = df["InvoiceNo"].str.startswith("C", na=False)
    valid = (~cancelled & df["InvoiceDate"].notna() & df["CustomerID"].notna() & df["Description"].notna()
             & df["Quantity"].gt(0) & df["UnitPrice"].gt(0))
    df = df.loc[valid].copy()
    df["Revenue"] = (df["Quantity"] * df["UnitPrice"]).round(2)
    df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)
    return df.reset_index(drop=True)

def prepare(output: Path = PROCESSED_DIR, refresh: bool = False) -> Path:
    """Execute download/load/clean and write a CSV for downstream analysis."""
    output.mkdir(parents=True, exist_ok=True)
    target = output / "clean_transactions.csv"
    if target.exists() and not refresh:
        return target
    cleaned = clean_transactions(load_raw(download_dataset()))
    cleaned.to_csv(target, index=False)
    return target

if __name__ == "__main__":
    print(f"Prepared: {prepare()}")
