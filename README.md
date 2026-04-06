# E-Commerce Sales Analysis

SQL and Python analysis of 400,000+ real retail transactions using SQLite, pandas and matplotlib.

## Project Overview
This project analyses an online retail dataset containing 500,000+ transactions 
from 37 countries, covering the period 2010–2011. The goal is to extract 
actionable business insights using SQL queries and Python automation.

## Key Findings
- Total revenue: $8.9 million across 18,532 orders
- UK accounts for 82% of revenue; Germany and Netherlands are key growth markets
- Revenue peaked in November 2011 ($1.16M) showing strong seasonal trends
- Top customer generated $280,000 in revenue across 73 orders

## Tech Stack
- **Python** — pandas, SQLAlchemy, matplotlib
- **SQL** — SQLite (syntax compatible with Oracle & PostgreSQL)
- **Tools** — Git, VS Code, Jupyter

## Project Structure
```
sql-sales-analysis/
├── data/               # Raw Excel file and SQLite database
├── scripts/
│   ├── load_data.py    # ETL pipeline: extract, clean and load data
│   ├── analysis.py     # SQL queries and business insights
│   └── visualise.py    # Chart generation
├── output/             # Generated charts (PNG)
└── README.md
```

## How to Run
```bash
# Clone the repo
git clone https://github.com/surbsur/sql-sales-analysis.git
cd sql-sales-analysis

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install pandas sqlalchemy matplotlib seaborn openpyxl

# Run ETL pipeline
python3 scripts/load_data.py

# Run SQL analysis
python3 scripts/analysis.py

# Generate charts
python3 scripts/visualise.py
```

## Charts

### Monthly Revenue Trend
![Monthly Revenue](output/monthly_trend.png)

### Top 10 Countries by Revenue
![Top Countries](output/top_countries.png)

### Top 10 Best Selling Products
![Top Products](output/top_products.png)

## Data Source
UCI Machine Learning Repository — Online Retail Dataset  
540,000+ transactions from a UK-based online retailer (2010–2011)

## Author
**Surya Surendran**  
M.Sc. E-Government, University of Koblenz  
[LinkedIn](https://www.linkedin.com/in/surya-surendran-aab448200/)
