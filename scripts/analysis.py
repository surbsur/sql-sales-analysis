import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///data/sales.db")

def run_query(title, query):
    print(f"\n{'='*55}")
    print(f" {title}")
    print(f"{'='*55}")
    with engine.connect() as conn:
        df = pd.read_sql(text(query), conn)
        print(df.to_string(index=False))
    return df

# ── 1. OVERALL SALES SUMMARY ────────────────────────────────
run_query("Overall Sales Summary", """
    SELECT
        COUNT(DISTINCT InvoiceNo)   AS total_orders,
        COUNT(DISTINCT CustomerID)  AS total_customers,
        COUNT(DISTINCT Country)     AS total_countries,
        ROUND(SUM(TotalPrice), 2)   AS total_revenue
    FROM sales
""")

# ── 2. TOP 10 COUNTRIES BY REVENUE ──────────────────────────
run_query("Top 10 Countries by Revenue", """
    SELECT
        Country,
        COUNT(DISTINCT InvoiceNo)       AS orders,
        ROUND(SUM(TotalPrice), 2)       AS revenue
    FROM sales
    GROUP BY Country
    ORDER BY revenue DESC
    LIMIT 10
""")

# ── 3. TOP 10 BEST SELLING PRODUCTS ─────────────────────────
run_query("Top 10 Best Selling Products", """
    SELECT
        StockCode,
        Description,
        SUM(Quantity)               AS total_units_sold,
        ROUND(SUM(TotalPrice), 2)   AS total_revenue
    FROM sales
    GROUP BY StockCode, Description
    ORDER BY total_units_sold DESC
    LIMIT 10
""")

# ── 4. MONTHLY REVENUE TREND ────────────────────────────────
run_query("Monthly Revenue Trend", """
    SELECT
        STRFTIME('%Y-%m', InvoiceDate)  AS month,
        COUNT(DISTINCT InvoiceNo)       AS orders,
        ROUND(SUM(TotalPrice), 2)       AS revenue
    FROM sales
    GROUP BY month
    ORDER BY month
""")

# ── 5. TOP 10 CUSTOMERS BY REVENUE ──────────────────────────
run_query("Top 10 Customers by Revenue", """
    SELECT
        CustomerID,
        COUNT(DISTINCT InvoiceNo)       AS total_orders,
        ROUND(SUM(TotalPrice), 2)       AS total_spent
    FROM sales
    GROUP BY CustomerID
    ORDER BY total_spent DESC
    LIMIT 10
""")

# ── 6. AVERAGE ORDER VALUE BY COUNTRY ───────────────────────
run_query("Average Order Value by Country (Top 10)", """
    SELECT
        Country,
        ROUND(SUM(TotalPrice) / COUNT(DISTINCT InvoiceNo), 2) AS avg_order_value
    FROM sales
    GROUP BY Country
    ORDER BY avg_order_value DESC
    LIMIT 10
""")

print("\nAnalysis complete!")