# 📊 Sales Analytics & Business Intelligence

**Bilingual Portfolio Project (FR/EN)**

A reproducible Business Intelligence and Data Analytics pipeline built on the public **UCI Online Retail dataset**. This project transforms raw transactional data into actionable business insights through data cleaning, KPI analysis, ABC segmentation, and BI-ready outputs for Power BI and Excel.

## 🎯 Project Objectives

### 🇫🇷 Français
- Construire un pipeline analytique reproductible avec Python, Pandas et NumPy.
- Nettoyer et préparer les données transactionnelles.
- Analyser les performances commerciales à travers des KPI.
- Réaliser une segmentation ABC des clients et des produits.
- Documenter les transformations Power Query.
- Fournir des mesures DAX et un guide avancé Excel.
- Préparer les données pour leur exploitation dans Power BI.

### 🇬🇧 English
- Build a reproducible analytics pipeline using Python, Pandas and NumPy.
- Clean and transform transactional data.
- Analyze business performance through KPIs.
- Perform ABC customer and product segmentation.
- Document Power Query transformations.
- Provide DAX measures and an advanced Excel guide.
- Prepare datasets for Power BI reporting.

## 📂 Dataset

**Source:** [UCI Machine Learning Repository – Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)

A real-world transactional dataset containing retail purchases, customer information, product descriptions, quantities and prices.

## 🏗️ Project Architecture

```text
UCI Online Retail Dataset
          |
          v
  src/prepare_data.py
          |
          v
data/processed/
clean_transactions.csv
          |
          v
   src/analysis.py
          |
          v
    KPI CSV Files
          |
     +----+-----+
     |    |     |
     v    v     v
  Reports  Power BI  Excel
```

## 🛠️ Tech Stack

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Business Intelligence:** Power BI, DAX, Power Query
- **Spreadsheet Analysis:** Microsoft Excel
- **Testing:** Pytest
- **Version Control:** Git, GitHub

## 📁 Project Structure

```text
sales-analytics-bi/
│
├── data/
│   └── processed/
│       └── clean_transactions.csv
│
├── src/
│   ├── prepare_data.py
│   └── analysis.py
│
├── notebooks/
│   └── 01_exploration.py
│
├── reports/
│   └── metrics.md
│
├── tests/
├── requirements.txt
└── README.md
```

## ⚡ Quickstart

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd sales-analytics-bi
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the pipeline

```bash
python src/prepare_data.py
python src/analysis.py
python notebooks/01_exploration.py
```

### 6. Run tests

```bash
pytest -q
```

## 📈 Key Analytical Outputs

| Output | Description |
|---|---|
| `monthly_kpis.csv` | Monthly revenue, orders, customers, units and average basket value |
| `top_products.csv` | Products ranked by generated revenue |
| `abc_customers.csv` | Customer revenue, cumulative contribution and ABC classification |

## 📊 Business Intelligence Features

- Revenue and sales performance analysis.
- Monthly business trends.
- Top-selling products identification.
- Customer segmentation using ABC analysis.
- Power BI-ready datasets.
- DAX measures and Power Query documentation.
- Advanced Excel analysis guide.

## 📌 Expected Business Value

This project demonstrates how raw transactional data can be transformed into structured business intelligence, supporting sales monitoring, customer prioritization and data-driven decision-making.

## 👨‍💻 Author

**Computer Engineering Student | Data Analytics | Business Intelligence | Data Science**

