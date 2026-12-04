# Model artifacts

Les artefacts `*.joblib` et `*.pkl` sont générés par les scripts mais ignorés par Git afin d’éviter de versionner des fichiers lourds. Recréer les modèles avec :

```bash
python -m src.train_classification
python -m src.train_regression
```

En production, utiliser un registry (MLflow, DVC ou object storage) et conserver les versions des données, dépendances et métriques.
