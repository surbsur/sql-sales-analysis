import pandas as pd
from sqlalchemy import create_engine

# ── 1. EXTRACT ──────────────────────────────────────────────
print("Loading data from Excel...")
df = pd.read_excel("data/ecommerce_sales.xlsx", sheet_name="Online Retail")

# ── 2. TRANSFORM ────────────────────────────────────────────
print("Cleaning data...")

# Drop rows with missing CustomerID
df = df.dropna(subset=["CustomerID"])

# Remove cancelled orders (InvoiceNo starts with 'C')
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# Remove negative quantities and prices
df = df[df["Quantity"] > 0]
df = df[df["UnitPrice"] > 0]

# Add a TotalPrice column
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

# Clean up CustomerID
df["CustomerID"] = df["CustomerID"].astype(int)

print(f"Clean rows: {len(df):,}")
print(f"Columns: {list(df.columns)}")

# ── 3. LOAD ─────────────────────────────────────────────────
print("Loading into SQLite database...")
engine = create_engine("sqlite:///data/sales.db")
df.to_sql("sales", engine, if_exists="replace", index=False)

print("Done! Database created at data/sales.db")