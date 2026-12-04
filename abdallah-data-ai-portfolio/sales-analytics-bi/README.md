# Sales Analytics & Business Intelligence

**Projet portfolio bilingue FR/EN** — un pipeline reproductible qui transforme le dataset public **UCI Online Retail** en indicateurs commerciaux, segmentation ABC et briques prêtes pour Power BI.

## Objectifs / Goals

- **FR :** démontrer une chaîne analytique robuste avec pandas/numpy, documenter Power Query, fournir des mesures DAX et un guide Excel avancé.
- **EN:** demonstrate a reproducible analytics workflow with pandas/numpy, documented Power Query steps, DAX measures and an advanced Excel guide.

## Source et périmètre

Source officielle : [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail), téléchargement scripté depuis `https://archive.ics.uci.edu/static/public/352/online+retail.zip`. Aucune donnée binaire n’est versionnée. Le jeu couvre des transactions de détail et inclut des annulations, prix/quantités invalides et identifiants clients manquants.

## Architecture

```text
UCI ZIP -> src/prepare_data.py -> data/processed/clean_transactions.csv
                                      |
                         src/analysis.py -> KPI CSV
                                      |
             reports/metrics.md / notebooks / Power BI / Excel
```

- `src/prepare_data.py` : téléchargement, lecture Excel, validation, suppression des annulations (`InvoiceNo` commençant par C), lignes non positives et clients inconnus; création de `Revenue` et `Month`.
- `src/analysis.py` : KPI mensuels, top produits et ABC **clients**. Le choix client est intentionnel : `CustomerID` permet une lecture actionnable de la concentration du chiffre d’affaires et des priorités de rétention.
- `notebooks/01_exploration.py` : exploration lisible, exécutable comme script.
- `powerbi/measures.dax` : mesures à copier dans Power BI.

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/prepare_data.py
python src/analysis.py
python notebooks/01_exploration.py
pytest -q
```

Le premier script crée `data/raw/online-retail.zip` et `data/processed/clean_transactions.csv`; ces fichiers sont ignorés par Git. Utilisez `python -c "from src.prepare_data import prepare; prepare(refresh=True)"` pour forcer un nouveau téléchargement.

## Power Query / Excel avancé

1. **Power Query :** `Web.Contents` sur l’URL source, décompresser le ZIP, sélectionner le workbook, promouvoir les en-têtes, typer `InvoiceDate`, `Quantity`, `UnitPrice`, filtrer les annulations et valeurs positives, puis ajouter `Revenue = [Quantity] * [UnitPrice]` et `Month = Date.StartOfMonth([InvoiceDate])`. Conserver les étapes nommées (`Source`, `Extract`, `Types`, `FilterValidSales`, `AddRevenue`) pour auditabilité.
2. **Power BI :** charger le CSV nettoyé, créer une table calendrier `Date`, relier `Date[Date]` à la date de facture et ajouter `powerbi/measures.dax`.
3. **Excel avancé :** importer `clean_transactions.csv` via Power Query plutôt que copier-coller; charger les agrégats dans le modèle de données; créer des TCD par `Month`, `Country`, `Description`, segments ABC; utiliser segments chronologiques, `GETPIVOTDATA`/formules structurées et contrôles de qualité (lignes, revenus, date min/max).

## Résultats attendus / Expected outputs

- `monthly_kpis.csv` : chiffre d’affaires, commandes, clients, unités, panier moyen par mois.
- `top_products.csv` : produits classés par chiffre d’affaires.
- `abc_customers.csv` : revenu cumulé et classes A/B/C.
- Dashboard recommandé : cartes KPI, courbe mensuelle, barres top produits, Pareto/ABC clients, filtres pays et période.

Les valeurs exactes sont calculées localement à partir de la version téléchargée; elles ne sont pas figées dans le dépôt afin d’éviter la dérive de données.

## Limites / Limitations

- Dataset historique et spécifique à un retailer : pas de causalité, marge, coûts, stock ou attribution marketing.
- Les annulations sont exclues; une analyse de retours séparée serait nécessaire.
- Les clients sans `CustomerID` sont exclus des KPI clients.
- L’ABC est un classement descriptif par revenu cumulé, non une recommandation automatique de budget.
- Le script dépend d’un accès réseau initial et de la disponibilité de l’URL UCI.

## Qualité et licence

Le code est typé autant que possible, exécutable sans Power BI et couvert par des tests unitaires sur données synthétiques en mémoire. Vérifiez les conditions de licence et de citation de l’UCI avant redistribution du dataset.
