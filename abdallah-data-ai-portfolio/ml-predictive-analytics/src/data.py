"""Load the public scikit-learn datasets and create deterministic splits."""
from dataclasses import dataclass
import pandas as pd
from sklearn.datasets import load_diabetes, load_wine
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42

@dataclass(frozen=True)
class DatasetBundle:
    X: pd.DataFrame
    y: pd.Series
    feature_names: list[str]
    target_name: str
    description: str

def load_wine_data() -> DatasetBundle:
    d = load_wine(as_frame=True)
    return DatasetBundle(d.data, d.target.rename("target"), list(d.feature_names), "target", "Wine classification dataset from scikit-learn.")

def load_diabetes_data() -> DatasetBundle:
    d = load_diabetes(as_frame=True)
    return DatasetBundle(d.data, d.target.rename("target"), list(d.feature_names), "target", "Diabetes regression dataset from scikit-learn.")

def split_data(bundle: DatasetBundle, test_size=.2, stratify=False, random_state=RANDOM_STATE):
    return train_test_split(bundle.X, bundle.y, test_size=test_size, random_state=random_state, stratify=bundle.y if stratify else None)
