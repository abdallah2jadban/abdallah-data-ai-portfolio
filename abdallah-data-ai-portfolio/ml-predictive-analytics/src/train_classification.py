from pathlib import Path
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from .data import RANDOM_STATE, load_wine_data, split_data
from .evaluate import compare_models, save_json

def main():
    Path("reports").mkdir(exist_ok=True); Path("models").mkdir(exist_ok=True)
    d = load_wine_data(); Xtr, Xte, ytr, yte = split_data(d, stratify=True)
    models = {
        "logistic_regression": Pipeline([("scale", StandardScaler()), ("model", LogisticRegression(max_iter=2000, random_state=RANDOM_STATE))]),
        "random_forest": RandomForestClassifier(n_estimators=300, random_state=RANDOM_STATE, n_jobs=-1),
    }
    table, raw = compare_models(models, Xtr, ytr, {"accuracy": "accuracy", "f1_weighted": "f1_weighted"})
    table.to_csv("reports/classification_cv.csv", index=False)
    name = str(table.sort_values("f1_weighted_mean", ascending=False).iloc[0].model)
    model = models[name].fit(Xtr, ytr); pred = model.predict(Xte)
    out = {"task": "classification", "dataset": "Wine", "random_state": RANDOM_STATE, "selected_model": name, "test": {"accuracy": accuracy_score(yte, pred), "balanced_accuracy": balanced_accuracy_score(yte, pred), "f1_weighted": f1_score(yte, pred, average="weighted")}, "cv": raw}
    save_json(out, "reports/classification_metrics.json"); joblib.dump(model, "models/wine_classifier.joblib")
    print(f"Best model: {name}; test metrics: {out['test']}")

if __name__ == "__main__": main()
