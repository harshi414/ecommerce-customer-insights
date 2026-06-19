import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cleaned_retail.csv")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

sns.set_theme(style="whitegrid")
os_import = __import__("os")
os_import.makedirs("charts", exist_ok=True)

# ── Chart 1: Monthly Revenue Trend ────────────────
monthly = df.groupby("Month")["TotalPrice"].sum().reset_index()
plt.figure(figsize=(14, 5))
plt.plot(monthly["Month"], monthly["TotalPrice"], marker="o", color="#4F46E5", linewidth=2)
plt.xticks(rotation=45, ha="right")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.tight_layout()
plt.savefig("charts/monthly_revenue.png")
plt.show()
print("Chart 1 saved")

# ── Chart 2: Top 10 Products by Revenue ───────────
top_products = df.groupby("Description")["TotalPrice"].sum().nlargest(10).reset_index()
plt.figure(figsize=(12, 6))
sns.barplot(data=top_products, x="TotalPrice", y="Description", palette="Blues_r")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/top_products.png")
plt.show()
print("Chart 2 saved")

# ── Chart 3: Top 10 Countries by Revenue ──────────
top_countries = df.groupby("Country")["TotalPrice"].sum().nlargest(10).reset_index()
plt.figure(figsize=(10, 5))
sns.barplot(data=top_countries, x="TotalPrice", y="Country", palette="Greens_r")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/top_countries.png")
plt.show()
print("Chart 3 saved")

# ── Chart 4: Orders by Day of Week ────────────────
df["DayOfWeek"] = df["InvoiceDate"].dt.day_name()
day_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
day_counts = df.groupby("DayOfWeek")["Invoice"].nunique().reindex(day_order).reset_index()
plt.figure(figsize=(10, 5))
sns.barplot(data=day_counts, x="DayOfWeek", y="Invoice", palette="Purples_r")
plt.title("Number of Orders by Day of Week")
plt.xlabel("Day")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/orders_by_day.png")
plt.show()
print("Chart 4 saved")

# ── Chart 5: Revenue Distribution (Histogram) ─────
plt.figure(figsize=(10, 5))
df[df["TotalPrice"] < 500]["TotalPrice"].hist(bins=80, color="#F59E0B", edgecolor="white")
plt.title("Order Value Distribution (under £500)")
plt.xlabel("Order Value (£)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/revenue_distribution.png")
plt.show()
print("Chart 5 saved")

print("\nAll 5 charts saved in the 'charts' folder!")
import matplotlib
matplotlib.use("Agg")  # saves without showing popups