# Customer Behavior Analytics & Insight Generation System

##  Project Overview
Retail organizations generate massive volumes of transactional data every day. However, without systematic analysis, this data remains underutilized.  
This project implements an **end-to-end Exploratory Data Analysis (EDA) pipeline** to analyze customer purchasing behaviour across regions, product categories, and time.

The system cleans raw transactional data, stores it in a SQLite database, performs SQL-based and statistical analysis, visualizes key trends, and generates **business-ready insights** to support marketing and inventory planning decisions.

## Project Structure

```
├── data/
│   ├── raw/
│   │   └── online_retail.xlsx              # Original dataset
│   └── processed/
│       └── cleaned_data.csv                # After cleaning & transformation
│
├── database/
│   ├── customer_data.db                    # SQLite database
│   ├── schema.sql                          # Table creation SQL
│   └── queries.sql                         # Analysis SQL queries
│
├── src/
│   ├── __init__.py
│   ├── db_loader.py                        # DB config + connection + CSV → SQLite
│   ├── data_cleaning_transformation.py     # Cleaning + feature engineering
│   ├── data_analysis.py                    # Descriptive stats + SQL analysis
│   └── data_visualization.py               # Charts & plots
│
├── reports/
│   ├── eda_report.pdf                      # Written insights
│   └── images/
│       ├── sales_by_country.png
│       ├── monthly_sales_trend.png
│       └── correlation_heatmap.png
│
├── main.py                                 # Runs full pipeline
├── requirements.txt
└── README.md
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the pipeline:
```bash
python main.py
```

## File Responsibilities

- **db_loader.py**: Database connection and data loading
- **data_cleaning_transformation.py**: Data cleaning and feature engineering
- **data_analysis.py**: SQL queries and descriptive statistics
- **data_visualization.py**: Chart generation
- **main.py**: Orchestrates the full pipeline

## Output

- Cleaned data: `data/processed/cleaned_data.csv`
- SQLite database: `database/customer_data.db`
- Visualizations: `reports/images/`
