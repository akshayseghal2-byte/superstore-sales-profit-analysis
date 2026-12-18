from pathlib import Path
import sqlite3
import pandas as pd

base_dir = Path(__file__).resolve().parent
csv_path = base_dir / "SampleSuperstore 2.csv"
df = pd.read_csv(csv_path)

conn = sqlite3.connect(":memory:")
df.to_sql("superstore", conn, index=False, if_exists="replace")

# 1. Region-wise Sales, Profit & Profit Margin %
region_query = """
SELECT
    Region,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND((SUM(Profit) * 100.0) / SUM(Sales), 2) AS profit_margin_pct
FROM superstore
GROUP BY Region
ORDER BY total_profit DESC;
"""

region_df = pd.read_sql(region_query, conn)
region_csv = base_dir / "region_summary.csv"
region_df.to_csv(region_csv, index=False)

print("\n--- Region Summary ---")
print(region_df.to_string(index=False))
print(f"Saved: {region_csv}")

# 2. Loss-making Sub-Categories (with avg discount %)
loss_query = """
SELECT
    Category,
    "Sub-Category" AS sub_category,
    ROUND(AVG(Discount) * 100, 1) AS avg_discount_pct,
    ROUND(SUM(Profit), 2) AS total_profit
FROM superstore
GROUP BY Category, "Sub-Category"
HAVING SUM(Profit) < 0
ORDER BY total_profit ASC;
"""

loss_df = pd.read_sql(loss_query, conn)
loss_csv = base_dir / "loss_subcategories.csv"
loss_df.to_csv(loss_csv, index=False)

print("\n--- Loss-Making Sub-Categories ---")
print(loss_df.to_string(index=False))
print(f"Saved: {loss_csv}")