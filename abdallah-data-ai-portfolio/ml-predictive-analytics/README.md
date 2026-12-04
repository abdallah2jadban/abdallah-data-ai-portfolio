# ML Predictive Analytics — EDA, classification & regression

Projet portfolio bilingue FR/EN démontrant une démarche reproductible de data science : exploration, préparation, comparaison robuste et évaluation. Données exclusivement publiques et réelles via `scikit-learn` : **Wine** pour la classification et **Diabetes** pour la régression.

## Quickstart / Démarrage

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m src.train_classification
python -m src.train_regression
python notebooks/01_eda_and_models.py
pytest -q
```

Les scripts utilisent `random_state=42`, encapsulent la standardisation dans des Pipelines pour éviter les fuites, comparent les modèles par validation croisée à 5 folds puis évaluent le meilleur sur un hold-out. Rapports JSON/CSV : `reports/`; figures EDA : `reports/figures/`; artefacts lourds dans `models/` (ignorés par Git). Classification : accuracy, balanced accuracy, F1 pondéré. Régression : MAE, RMSE, R². CPU only, aucun GPU requis.

## Structure / Project layout

```text
src/data.py                    # chargement public et split déterministe
src/evaluate.py                # cross-validation et métriques
src/train_classification.py    # Wine : Logistic Regression / Random Forest
src/train_regression.py        # Diabetes : Ridge / Random Forest
notebooks/01_eda_and_models.py # EDA exécutable
models/README.md               # politique des artefacts
tests/test_models.py           # tests de données, déterminisme, sorties
.github/workflows/ci.yml       # CI Python 3.10–3.12
```

## Optional PyTorch / TensorFlow

Les frameworks deep learning sont volontairement optionnels et absents des dépendances de base. Pour brancher un MLP, conserver les mêmes splits et la standardisation, puis remplacer le modèle par `torch.nn.Sequential(Linear, ReLU, Dropout, Linear)` ou `tf.keras.Sequential([Dense, Dropout, Dense])`. Fixer les seeds Python/NumPy/framework, entraîner uniquement sur le train, évaluer sur le même test et ajouter les métriques aux JSON. Installer `torch` ou `tensorflow` séparément selon le besoin ; la CI reste scikit-learn/CPU.

## Limitations / Extensions

Ces datasets sont pédagogiques et ne constituent pas un système médical. Extensions naturelles : courbes ROC et calibration, permutation importance/SHAP, tuning imbriqué, suivi d’expériences MLflow/DVC et registry de modèles.

## License / Licence

Code fourni à des fins pédagogiques et de portfolio. Les datasets sont distribués par scikit-learn et restent soumis à leurs conditions et sources respectives.
