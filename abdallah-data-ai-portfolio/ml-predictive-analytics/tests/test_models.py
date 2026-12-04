import json
from pathlib import Path
from src.data import load_wine_data, load_diabetes_data, split_data
from src.train_classification import main as train_classification
from src.train_regression import main as train_regression

def test_public_datasets():
    assert load_wine_data().X.shape == (178, 13)
    assert load_diabetes_data().X.shape == (442, 10)

def test_split_is_deterministic():
    b = load_wine_data(); a = split_data(b, stratify=True); c = split_data(b, stratify=True)
    assert a[0].equals(c[0]) and a[2].equals(c[2])

def test_training_writes_reports(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path); train_classification(); train_regression()
    for path in (Path("reports/classification_metrics.json"), Path("reports/regression_metrics.json")):
        assert path.exists() and json.loads(path.read_text())["random_state"] == 42
