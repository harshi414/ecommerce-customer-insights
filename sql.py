import pandas as pd
import sqlite3

# ── Load cleaned data ──────────────────────────────
df = pd.read_csv("cleaned_retail.csv")

# ── Create SQLite database ─────────────────────────
conn = sqlite3.connect("retail.db")
df.to_sql("retail", conn, if_exists="replace", index=False)
print("Database created successfully!")

# ── Query 1: Total Revenue ─────────────────────────
q1 = pd.read_sql_query("""
    SELECT ROUND(SUM(TotalPrice), 2) AS Total_Revenue
    FROM retail
""", conn)
print("\n--- Total Revenue ---")
print(q1)

# ── Query 2: Top 10 Products by Revenue ───────────
q2 = pd.read_sql_query("""
    SELECT Description,
           SUM(Quantity) AS Total_Qty,
           ROUND(SUM(TotalPrice), 2) AS Revenue
    FROM retail
    GROUP BY Description
    ORDER BY Revenue DESC
    LIMIT 10
""", conn)
print("\n--- Top 10 Products ---")
print(q2)

# ── Query 3: Top 10 Countries by Revenue ──────────
q3 = pd.read_sql_query("""
    SELECT Country,
           COUNT(DISTINCT Invoice) AS Total_Orders,
           ROUND(SUM(TotalPrice), 2) AS Revenue
    FROM retail
    GROUP BY Country
    ORDER BY Revenue DESC
    LIMIT 10
""", conn)
print("\n--- Top 10 Countries ---")
print(q3)

# ── Query 4: Monthly Revenue Trend ────────────────
q4 = pd.read_sql_query("""
    SELECT SUBSTR(InvoiceDate, 1, 7) AS Month,
           ROUND(SUM(TotalPrice), 2) AS Monthly_Revenue
    FROM retail
    GROUP BY Month
    ORDER BY Month
""", conn)
print("\n--- Monthly Revenue Trend ---")
print(q4)

# ── Query 5: Repeat vs One-time Customers ─────────
q5 = pd.read_sql_query("""
    SELECT
        COUNT(DISTINCT CASE WHEN order_count > 1 THEN "Customer ID" END) AS Repeat_Customers,
        COUNT(DISTINCT CASE WHEN order_count = 1 THEN "Customer ID" END) AS OneTime_Customers
    FROM (
        SELECT "Customer ID", COUNT(DISTINCT Invoice) AS order_count
        FROM retail
        GROUP BY "Customer ID"
    )
""", conn)
print("\n--- Repeat vs One-time Customers ---")
print(q5)

conn.close()
print("\nAll queries done!")