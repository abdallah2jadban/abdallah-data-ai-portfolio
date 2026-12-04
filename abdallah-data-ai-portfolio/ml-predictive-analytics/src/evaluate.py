"""Cross-validation and report persistence helpers."""
import json
from pathlib import Path
import pandas as pd
from sklearn.model_selection import cross_validate

def save_json(payload, path):
    p = Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(payload, indent=2, ensure_ascii=False, default=float) + "\n", encoding="utf-8")

def compare_models(models, X, y, scoring, cv=5):
    rows, raw = [], {}
    for name, model in models.items():
        result = cross_validate(model, X, y, scoring=scoring, cv=cv, n_jobs=-1)
        means = {m: float(result[f"test_{m}"].mean()) for m in scoring}
        stds = {m: float(result[f"test_{m}"].std()) for m in scoring}
        rows.append({"model": name, **{f"{m}_mean": v for m, v in means.items()}, **{f"{m}_std": stds[m] for m in scoring}})
        raw[name] = {k: [float(v) for v in vals] for k, vals in result.items() if k.startswith("test_")}
    return pd.DataFrame(rows), raw
