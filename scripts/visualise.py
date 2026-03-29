import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from sqlalchemy import create_engine, text
import os

os.makedirs("output", exist_ok=True)
engine = create_engine("sqlite:///data/sales.db")

def q(query):
    with engine.connect() as conn:
        return pd.read_sql(text(query), conn)

# ── CHART 1: Top 10 Countries by Revenue ────────────────────
df1 = q("""
    SELECT Country, ROUND(SUM(TotalPrice), 2) AS revenue
    FROM sales GROUP BY Country
    ORDER BY revenue DESC LIMIT 10
""")
fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.barh(df1["Country"][::-1], df1["revenue"][::-1], color="#1F5C99")
ax.set_xlabel("Revenue (£)")
ax.set_title("Top 10 Countries by Revenue", fontsize=14, fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
plt.tight_layout()
plt.savefig("output/top_countries.png", dpi=150)
plt.close()
print("Saved: top_countries.png")

# ── CHART 2: Monthly Revenue Trend ──────────────────────────
df2 = q("""
    SELECT STRFTIME('%Y-%m', InvoiceDate) AS month,
           ROUND(SUM(TotalPrice), 2) AS revenue
    FROM sales GROUP BY month ORDER BY month
""")
fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(df2["month"], df2["revenue"], marker="o", color="#1F5C99", linewidth=2)
ax.fill_between(df2["month"], df2["revenue"], alpha=0.1, color="#1F5C99")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (£)")
ax.set_title("Monthly Revenue Trend (2010–2011)", fontsize=14, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/monthly_trend.png", dpi=150)
plt.close()
print("Saved: monthly_trend.png")

# ── CHART 3: Top 10 Best Selling Products ───────────────────
df3 = q("""
    SELECT Description, SUM(Quantity) AS total_units
    FROM sales GROUP BY Description
    ORDER BY total_units DESC LIMIT 10
""")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df3["Description"][::-1], df3["total_units"][::-1], color="#E67E22")
ax.set_xlabel("Units Sold")
ax.set_title("Top 10 Best Selling Products", fontsize=14, fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
plt.tight_layout()
plt.savefig("output/top_products.png", dpi=150)
plt.close()
print("Saved: top_products.png")

print("\nAll charts saved to output/ folder!")