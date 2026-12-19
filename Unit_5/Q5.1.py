# Name: B Yakshita
# ERP Number: RU-25-10371
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import pandas as pd

# Create at least 15 sales transactions with intentional missing values.
data = {
    "Order_ID": list(range(1001, 1017)),
    "Date": ["2026-12-01", "2026-12-01", "2026-12-02", "2026-12-02", "2026-12-03", "2026-12-03", "2026-12-04", "2026-12-04", "2026-12-05", "2026-12-05", "2026-12-06", "2026-12-06", "2026-12-07", "2026-12-07", "2026-12-08", "2026-12-08"],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West", "North", "South", "East", "West", "North", "South", "East", "West"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics", "Clothing", "Food", "Electronics", "Clothing", "Food", "Electronics", "Clothing", "Food", "Electronics", "Clothing", "Food", "Electronics"],
    "Product": ["Phone", "Shirt", "Rice", "Headphones", "Jeans", "Oil", "Laptop", "Jacket", "Wheat", "Tablet", "Shoes", "Tea", "Camera", "Dress", "Milk", "Speaker"],
    "Units_Sold": [2, 3, 5, 1, None, 4, 2, 3, 6, 1, 2, None, 2, 4, 5, 1],
    "Unit_Price": [15000, 800, 60, 2000, 1200, 150, None, 2500, 50, 18000, 2200, 300, 12000, None, 55, 3500]
}

df = pd.DataFrame(data)
# Add exactly two duplicate rows.
df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))
print("\nDuplicate rows before cleaning:", df.duplicated().sum())
print("Missing values before cleaning:\n", df.isnull().sum())

# Remove duplicate rows.
df = df.drop_duplicates().copy()

# Fill numerical missing values using each column's median.
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Fill missing text values using the mode of the relevant column.
for column in ["Date", "Region", "Category", "Product"]:
    if df[column].isnull().any():
        df[column] = df[column].fillna(df[column].mode()[0])

# Series arithmetic: pandas aligns values by their index during multiplication.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units * prices

# Demonstrate Series index alignment with two differently indexed Series.
sample_units = pd.Series([2, 3, 4], index=["A", "B", "C"])
sample_prices = pd.Series([100, 200, 300], index=["B", "C", "D"])
print("\n--- SERIES INDEX ALIGNMENT DEMO ---")
print("Units:\n", sample_units)
print("Prices:\n", sample_prices)
print("Aligned product (unmatched indexes become NaN):\n", sample_units * sample_prices)

print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))

# Filter records using loc and iloc.
print("\n--- LOC: NORTH REGION ORDERS ---")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\n--- ILOC: FIRST FIVE ROWS ---")
print(df.iloc[:5])

# Grouped summaries by Region and Category.
print("\n--- REGION-WISE SUMMARY ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- CATEGORY-WISE SUMMARY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nCleaned data saved to cleaned_sales.csv")
