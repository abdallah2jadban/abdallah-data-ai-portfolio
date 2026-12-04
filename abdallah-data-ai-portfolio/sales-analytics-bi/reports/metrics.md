# Metrics / Indicateurs

| Metric | Definition |
|---|---|
| Revenue / Chiffre d’affaires | `Quantity × UnitPrice`, after removing cancellations and invalid lines |
| Orders / Commandes | Distinct `InvoiceNo` on cleaned sales lines |
| Customers / Clients | Distinct non-null `CustomerID` |
| Units / Unités | Sum of positive `Quantity` |
| Average Order Value / Panier moyen | Revenue ÷ distinct orders |
| ABC clients | Cumulative revenue: A through 80%, B through 95%, C remainder |

Les chiffres finaux sont générés après téléchargement avec `python src/prepare_data.py` puis `python src/analysis.py`; les fichiers générés restent hors dépôt.
