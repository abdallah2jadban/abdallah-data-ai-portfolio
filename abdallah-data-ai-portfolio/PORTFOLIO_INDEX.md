# Data & AI Portfolio — Abdallah Jadban

Trois projets reproductibles démontrant une progression complète, de l’analyse métier au déploiement de modèles.

## Projets

### 1. Sales Analytics & Business Intelligence

**Dossier :** `sales-analytics-bi`

Pipeline basé sur le dataset public UCI Online Retail : nettoyage, KPI commerciaux, analyse exploratoire, segmentation ABC des clients, mesures DAX, documentation Power Query et recommandations Excel/Power BI.

**Stack :** Python, pandas, NumPy, Power Query, Power BI, DAX, Excel.

### 2. Machine Learning & Predictive Analytics

**Dossier :** `ml-predictive-analytics`

Étude reproductible de classification et régression sur les jeux publics Wine et Diabetes de scikit-learn : pipelines anti-fuite, validation croisée, comparaison de modèles, métriques et CI.

**Stack :** Python, pandas, NumPy, scikit-learn, PyTorch/TensorFlow (extensions documentées).

### 3. NLP, RAG & MLOps

**Dossier :** `nlp-rag-mlops`

Application RAG locale sans clé API : corpus Markdown, recherche TF-IDF de référence, adapters optionnels FAISS/ChromaDB/LangChain/Hugging Face, API FastAPI, suivi MLflow, Docker et GitHub Actions.

**Stack :** Hugging Face, LangChain, FAISS, ChromaDB, MLflow, FastAPI, Docker, GitHub Actions.

## Ordre de lecture recommandé

1. Lire le README de chaque projet.
2. Installer les dépendances de base.
3. Exécuter les tests (`pytest -q`).
4. Générer les rapports ou lancer l’API selon le projet.
5. Activer les extensions optionnelles uniquement lorsque nécessaire.

Les données volumineuses, modèles et artefacts générés sont exclus de Git. Chaque dépôt documente ses sources, ses limites et son mode de reproduction.
