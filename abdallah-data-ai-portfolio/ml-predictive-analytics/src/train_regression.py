from pathlib import Path
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from .data import RANDOM_STATE, load_diabetes_data, split_data
from .evaluate import compare_models, save_json

def main():
    Path("reports").mkdir(exist_ok=True); Path("models").mkdir(exist_ok=True)
    d = load_diabetes_data(); Xtr, Xte, ytr, yte = split_data(d)
    models = {
        "ridge": Pipeline([("scale", StandardScaler()), ("model", Ridge(alpha=1.0))]),
        "random_forest": RandomForestRegressor(n_estimators=300, random_state=RANDOM_STATE, n_jobs=-1),
    }
    table, raw = compare_models(models, Xtr, ytr, {"r2": "r2", "neg_mae": "neg_mean_absolute_error", "neg_rmse": "neg_root_mean_squared_error"})
    table.to_csv("reports/regression_cv.csv", index=False)
    name = str(table.sort_values("r2_mean", ascending=False).iloc[0].model)
    model = models[name].fit(Xtr, ytr); pred = model.predict(Xte)
    out = {"task": "regression", "dataset": "Diabetes", "random_state": RANDOM_STATE, "selected_model": name, "test": {"mae": mean_absolute_error(yte, pred), "rmse": mean_squared_error(yte, pred) ** .5, "r2": r2_score(yte, pred)}, "cv": raw}
    save_json(out, "reports/regression_metrics.json"); joblib.dump(model, "models/diabetes_regressor.joblib")
    print(f"Best model: {name}; test metrics: {out['test']}")

if __name__ == "__main__": main()
