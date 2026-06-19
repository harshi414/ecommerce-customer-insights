import pandas as pd

# ── Load ──────────────────────────────────────────
df = pd.read_csv("online_retail_II.csv", encoding="latin1")
print("Original shape:", df.shape)

# ── Step 1: Remove rows with missing Customer ID ──
df = df.dropna(subset=["Customer ID"])
print("After removing missing Customer ID:", df.shape)

# ── Step 2: Remove rows with missing Description ──
df = df.dropna(subset=["Description"])
print("After removing missing Description:", df.shape)

# ── Step 3: Remove cancelled orders (Invoice starts with 'C') ──
df = df[~df["Invoice"].astype(str).str.startswith("C")]
print("After removing cancellations:", df.shape)

# ── Step 4: Remove negative or zero quantity/price ──
df = df[df["Quantity"] > 0]
df = df[df["Price"] > 0]
print("After removing invalid quantity/price:", df.shape)

# ── Step 5: Fix data types ──
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Customer ID"] = df["Customer ID"].astype(int)

# ── Step 6: Create TotalPrice column ──
df["TotalPrice"] = df["Quantity"] * df["Price"]

# ── Step 7: Final check ──
print("\nCleaned shape:", df.shape)
print("\nMissing values after cleaning:\n", df.isnull().sum())
print("\nSample data:\n", df.head())

# ── Step 8: Save cleaned data ──
df.to_csv("cleaned_retail.csv", index=False)
print("\nCleaned file saved as cleaned_retail.csv")