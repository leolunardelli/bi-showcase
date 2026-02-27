# BI Showcase — Data Analysis & Dashboard

<div align="center">

![BI Showcase](https://img.shields.io/badge/BI%20Showcase-Data%20Analysis-F7931E?style=for-the-badge&logo=python&logoColor=white)

**Data analysis project using a public dataset, SQL queries, Python/Pandas transformations, and interactive dashboards.**

[![CI](https://github.com/leolunardelli/bi-showcase/actions/workflows/ci.yml/badge.svg)](https://github.com/leolunardelli/bi-showcase/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square)](LICENSE)

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=flat-square&logo=pandas)](https://pandas.pydata.org)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=flat-square&logo=sqlite)](https://sqlite.org)
[![Plotly](https://img.shields.io/badge/Plotly-5.x-3F4F75?style=flat-square&logo=plotly)](https://plotly.com)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter)](https://jupyter.org)

</div>

---

## Objective

Demonstrate data analysis and BI skills through a complete pipeline: raw data → SQL queries → Python transformations → interactive visualizations — using a real public dataset.

---

## Dataset

**[Superstore Sales Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)** (Kaggle)

- ~10,000 rows of retail sales transactions
- Fields: Order Date, Ship Date, Category, Sub-Category, Sales, Profit, Region, Customer, etc.
- Perfect for demonstrating aggregation, trend analysis, and segmentation

---

## Analysis Overview

| Analysis | Description | Output |
|----------|-------------|--------|
| **Sales by Category** | Revenue breakdown by product category | Bar chart |
| **Monthly Trend** | Sales & profit over time | Line chart |
| **Regional Performance** | Sales, profit, and margins by region | Choropleth map |
| **Top Products** | Best and worst performing products | Horizontal bar |
| **Customer Segmentation** | RFM analysis (Recency, Frequency, Monetary) | Scatter plot |
| **Profit Margin Analysis** | Category-level margin breakdown | Heatmap |
| **Year-over-Year Growth** | Annual growth rates by segment | Grouped bar |

---

## Tech Stack

| Technology | Purpose |
|-----------|---------|
| **Python 3.12** | Core programming language |
| **Pandas** | Data manipulation & aggregation |
| **SQLite** | SQL queries on the dataset |
| **Plotly** | Interactive charts & dashboards |
| **Jupyter Notebook** | Analysis documentation |
| **GitHub Actions** | CI — lint, test, notebook execution |

---

## Screenshots

<!-- Add screenshots of your dashboards here -->
<!-- ![Sales Dashboard](docs/screenshots/sales-dashboard.png) -->
<!-- ![Regional Analysis](docs/screenshots/regional-analysis.png) -->

---

## Getting Started

### Prerequisites

- Python >= 3.10
- pip

### Installation

```bash
git clone https://github.com/leolunardelli/bi-showcase.git
cd bi-showcase

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run the analysis notebook
jupyter notebook notebooks/analysis.ipynb
```

### Run SQL queries standalone

```bash
python src/sql_queries.py
```

### Run tests

```bash
python -m pytest tests/ -v
```

---

## Project Structure

```
bi-showcase/
├── data/
│   ├── raw/
│   │   └── superstore.csv         # Original dataset
│   └── processed/
│       └── superstore_clean.csv   # Cleaned data
├── notebooks/
│   ├── 01_exploration.ipynb       # Data exploration & cleaning
│   ├── 02_sql_analysis.ipynb      # SQL queries & aggregations
│   └── 03_dashboard.ipynb         # Interactive visualizations
├── src/
│   ├── __init__.py
│   ├── data_loader.py             # Load & validate data
│   ├── sql_queries.py             # SQL analysis functions
│   ├── transformations.py         # Pandas transformations
│   └── visualizations.py          # Plotly chart functions
├── tests/
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_sql_queries.py
│   └── test_transformations.py
├── docs/
│   └── screenshots/
├── .github/
│   ├── workflows/ci.yml
│   ├── dependabot.yml
│   └── workflows/codeql.yml
├── requirements.txt
├── setup.py
├── LICENSE
├── CHANGELOG.md
└── README.md
```

---

## SQL Highlights

```sql
-- Top 5 most profitable product sub-categories
SELECT sub_category, 
       ROUND(SUM(profit), 2) AS total_profit,
       ROUND(AVG(profit / sales) * 100, 2) AS avg_margin_pct
FROM superstore
GROUP BY sub_category
ORDER BY total_profit DESC
LIMIT 5;

-- Monthly sales trend
SELECT strftime('%Y-%m', order_date) AS month,
       ROUND(SUM(sales), 2) AS total_sales,
       COUNT(*) AS order_count
FROM superstore
GROUP BY month
ORDER BY month;
```

---

## Roadmap

- [x] Data exploration & cleaning
- [x] SQL queries for key metrics
- [x] Interactive Plotly charts
- [ ] Power BI dashboard export
- [ ] Streamlit web dashboard
- [ ] Automated monthly report generation
- [ ] Add more datasets for comparison

---

## Author

**Leonardo Lunardelli** — Data Analysis & BI

- [GitHub](https://github.com/leolunardelli)
- [LinkedIn](https://linkedin.com/in/leolunardelli)

## License

[MIT](LICENSE)
