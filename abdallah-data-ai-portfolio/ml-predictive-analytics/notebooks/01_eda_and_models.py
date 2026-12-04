"""Executable notebook-style EDA; run from repository root."""
from pathlib import Path
import sys
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.data import load_wine_data, load_diabetes_data
Path("reports/figures").mkdir(parents=True, exist_ok=True)
for name, bundle in (("wine", load_wine_data()), ("diabetes", load_diabetes_data())):
    print(name, bundle.X.shape)
    print(bundle.X.describe().T[["mean", "std", "min", "max"]])
    bundle.X.hist(figsize=(12, 8)); plt.tight_layout(); plt.savefig(f"reports/figures/{name}_feature_distributions.png", dpi=140); plt.close()
