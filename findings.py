import pandas as pd

df = pd.read_csv("cleaned_retail.csv")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

print("=" * 50)
print("   E-COMMERCE CUSTOMER INSIGHTS - KEY FINDINGS")
print("=" * 50)

# ── 1. Total Revenue ───────────────────────────────
total_rev = df["TotalPrice"].sum()
print(f"\n1. Total Revenue: £{total_rev:,.2f}")

# ── 2. Total Orders ────────────────────────────────
total_orders = df["Invoice"].nunique()
print(f"2. Total Unique Orders: {total_orders:,}")

# ── 3. Total Customers ─────────────────────────────
total_customers = df["Customer ID"].nunique()
print(f"3. Total Unique Customers: {total_customers:,}")

# ── 4. Average Order Value ─────────────────────────
aov = df.groupby("Invoice")["TotalPrice"].sum().mean()
print(f"4. Average Order Value: £{aov:,.2f}")

# ── 5. Top Product ─────────────────────────────────
top_product = df.groupby("Description")["TotalPrice"].sum().idxmax()
top_product_rev = df.groupby("Description")["TotalPrice"].sum().max()
print(f"5. Top Product: {top_product} (£{top_product_rev:,.2f})")

# ── 6. Top Country ─────────────────────────────────
top_country = df.groupby("Country")["TotalPrice"].sum().idxmax()
top_country_rev = df.groupby("Country")["TotalPrice"].sum().max()
print(f"6. Top Country: {top_country} (£{top_country_rev:,.2f})")

# ── 7. Peak Month ──────────────────────────────────
peak_month = df.groupby("Month")["TotalPrice"].sum().idxmax()
peak_rev = df.groupby("Month")["TotalPrice"].sum().max()
print(f"7. Peak Sales Month: {peak_month} (£{peak_rev:,.2f})")

# ── 8. Best Day of Week ────────────────────────────
df["DayOfWeek"] = df["InvoiceDate"].dt.day_name()
best_day = df.groupby("DayOfWeek")["TotalPrice"].sum().idxmax()
print(f"8. Best Sales Day: {best_day}")

# ── 9. Repeat Customer Rate ────────────────────────
customer_orders = df.groupby("Customer ID")["Invoice"].nunique()
repeat = (customer_orders > 1).sum()
total_cust = customer_orders.count()
rate = (repeat / total_cust) * 100
print(f"9. Repeat Customer Rate: {rate:.1f}%")

# ── 10. Most Active Country (by orders) ───────────
most_active = df.groupby("Country")["Invoice"].nunique().idxmax()
print(f"10. Most Active Country by Orders: {most_active}")

print("\n" + "=" * 50)
print("All findings extracted successfully!")
print("=" * 50)