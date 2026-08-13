import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import sys

print("Python being used:")
print(sys.executable)

import pandas as pd

print("Pandas version:")
print(pd.__version__)

np.random.seed(42)


n = 120

products = [
    "Laptop",
    "Smartphone",
    "Tablet",
    "Earbuds",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Printer"
]

categories = {
    "Laptop": "Computers",
    "Smartphone": "Mobiles",
    "Tablet": "Mobiles",
    "Headphones": "Accessories",
    "Keyboard": "Accessories",
    "Mouse": "Accessories",
    "Monitor": "Computers",
    "Printer": "Computers"
}

regions = [
    "North",
    "South",
    "East",
    "West"
]

price_ranges = {

    "Laptop": (50000, 85000),

    "Smartphone": (18000, 45000),

    "Tablet": (15000, 30000),

    "Earbuds": (1500, 6000),

    "Keyboard": (700, 2500),

    "Mouse": (400, 1800),

    "Monitor": (9000, 25000),

    "Printer": (7000, 22000)

}

product_weights = [
    0.10,   # Laptop
    0.18,   # Smartphone
    0.14,   # Tablet
    0.16,   # Earbuds
    0.12,   # Keyboard
    0.14,   # Mouse
    0.09,   # Monitor
    0.07    # Printer
]

dates = pd.date_range(
    "2025-01-01",
    "2025-12-31",
    periods=n
)

product_values = np.random.choice(
    products,
    size=n,
    p=product_weights
)


region_values = np.random.choice(
    regions,
    size=n,
    p=[
        0.27,   # North
        0.30,   # South
        0.20,   # East
        0.23    # West
    ]
)

quantity_values = np.random.randint(
    1,
    11,
    size=n
)

price_values = []


for product in product_values:

    low, high = price_ranges[product]

    price = np.random.randint(
        low,
        high + 1
    )

    price_values.append(price)

df = pd.DataFrame({

    "Order_ID":
        [f"ORD{1001 + i}" for i in range(n)],

    "Date":
        dates,

    "Product":
        product_values,

    "Category":
        [categories[p] for p in product_values],

    "Region":
        region_values,

    "Quantity":
        quantity_values,

    "Price":
        price_values

})


df["Revenue"] = (
    df["Quantity"] *
    df["Price"]
)

print("\n")
print("=" * 70)
print("COMPLETE SALES DATASET")
print("=" * 70)

print(df)

print("\n")
print("=" * 70)
print("FIRST 10 RECORDS")
print("=" * 70)

print(df.head(10))
print("\n")
print("=" * 70)
print("LAST 10 RECORDS")
print("=" * 70)

print(df.tail(10))

print("\n")
print("=" * 70)
print("DATASET INFORMATION")
print("=" * 70)

print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])

print("\nColumn Names:")
print(df.columns)


print("\n")
print("=" * 70)
print("DATA TYPES")
print("=" * 70)

print(df.dtypes)

print("\n")
print("=" * 70)
print("MISSING VALUES")
print("=" * 70)

print(df.isnull().sum())

print("\n")
print("=" * 70)
print("DUPLICATE ORDER IDs")
print("=" * 70)

print(
    "Duplicate Order IDs:",
    df["Order_ID"].duplicated().sum()
)


print("\n")
print("=" * 70)
print("REVENUE VALIDATION")
print("=" * 70)

revenue_check = (
    df["Revenue"] ==
    df["Quantity"] * df["Price"]
)

print(
    "Is Revenue = Quantity × Price?",
    revenue_check.all()
)

total_revenue = df["Revenue"].sum()

average_revenue = df["Revenue"].mean()

highest_revenue = df["Revenue"].max()

lowest_revenue = df["Revenue"].min()

print("\n")
print("=" * 70)
print("SALES ANALYSIS")
print("=" * 70)

print(
    f"Total Revenue   : ₹{total_revenue:,.2f}"
)

print(
    f"Average Revenue : ₹{average_revenue:,.2f}"
)

print(
    f"Highest Revenue : ₹{highest_revenue:,.2f}"
)

print(
    f"Lowest Revenue  : ₹{lowest_revenue:,.2f}"
)

highest_order = df.loc[
    df["Revenue"].idxmax()
]


print("\n")
print("ORDER WITH HIGHEST REVENUE")
print("=" * 70)

print(highest_order)

lowest_order = df.loc[
    df["Revenue"].idxmin()
]


print("\n")
print("ORDER WITH LOWEST REVENUE")
print("=" * 70)

print(lowest_order)

product_summary = (

    df.groupby("Product")

      .agg(

          Total_Quantity=(
              "Quantity",
              "sum"
          ),

          Total_Revenue=(
              "Revenue",
              "sum"
          ),

          Average_Revenue=(
              "Revenue",
              "mean"
          )

      )

      .sort_values(
          "Total_Quantity",
          ascending=False
      )
)

print("\n")
print("=" * 70)
print("PRODUCT ANALYSIS")
print("=" * 70)

print(product_summary)

best_product = (
    product_summary[
        "Total_Quantity"
    ].idxmax()
)

worst_product = (
    product_summary[
        "Total_Quantity"
    ].idxmin()
)

print("\n")
print(
    "Best-selling Product:",
    best_product
)

print(
    "Worst-selling Product:",
    worst_product
)

region_summary = (

    df.groupby("Region")

      .agg(

          Total_Revenue=(
              "Revenue",
              "sum"
          ),

          Total_Quantity=(
              "Quantity",
              "sum"
          ),

          Number_of_Orders=(
              "Order_ID",
              "count"
          )

      )

      .sort_values(
          "Total_Revenue",
          ascending=False
      )
)

print("\n")
print("=" * 70)
print("REGION ANALYSIS")
print("=" * 70)

print(region_summary)


best_region = (
    region_summary[
        "Total_Revenue"
    ].idxmax()
)

lowest_region = (
    region_summary[
        "Total_Revenue"
    ].idxmin()
)

print("\n")
print(
    "Best Region:",
    best_region
)

print(
    "Lowest-performing Region:",
    lowest_region
)


category_summary = (

    df.groupby("Category")

      .agg(

          Total_Revenue=(
              "Revenue",
              "sum"
          ),

          Total_Quantity=(
              "Quantity",
              "sum"
          )

      )

      .sort_values(
          "Total_Revenue",
          ascending=False
      )
)

print("\n")
print("=" * 70)
print("CATEGORY ANALYSIS")
print("=" * 70)

print(category_summary)

df["Month"] = (
    df["Date"]
    .dt
    .to_period("M")
    .astype(str)
)

monthly_summary = (

    df.groupby("Month")

      .agg(

          Total_Revenue=(
              "Revenue",
              "sum"
          ),

          Total_Quantity=(
              "Quantity",
              "sum"
          )

      )
)


print("\n")
print("=" * 70)
print("MONTHLY SALES ANALYSIS")
print("=" * 70)

print(monthly_summary)

product_revenue = (

    df.groupby("Product")["Revenue"]

      .sum()

      .sort_values(
          ascending=False
      )
)


plt.figure(figsize=(10, 6))

plt.bar(
    product_revenue.index,
    product_revenue.values
)

plt.title(
    "1. Total Revenue by Product"
)

plt.xlabel(
    "Product"
)

plt.ylabel(
    "Revenue (₹)"
)

plt.xticks(
    rotation=45
)

plt.tight_layout()

plt.show()


product_quantity = (

    df.groupby("Product")["Quantity"]

      .sum()

      .sort_values(
          ascending=False
      )
)


plt.figure(figsize=(10, 6))

plt.bar(
    product_quantity.index,
    product_quantity.values
)

plt.title(
    "2. Total Quantity Sold by Product"
)

plt.xlabel(
    "Product"
)

plt.ylabel(
    "Quantity Sold"
)

plt.xticks(
    rotation=45
)

plt.tight_layout()

plt.show()


category_revenue = (

    df.groupby("Category")["Revenue"]

      .sum()

      .sort_values(
          ascending=False
      )
)


plt.figure(figsize=(8, 6))

plt.bar(
    category_revenue.index,
    category_revenue.values
)

plt.title(
    "3. Revenue by Category"
)

plt.xlabel(
    "Category"
)

plt.ylabel(
    "Revenue (₹)"
)

plt.xticks(
    rotation=30
)

plt.tight_layout()

plt.show()

category_quantity = (

    df.groupby("Category")["Quantity"]

      .sum()

      .sort_values(
          ascending=False
      )
)


plt.figure(figsize=(8, 6))

plt.bar(
    category_quantity.index,
    category_quantity.values
)

plt.title(
    "4. Quantity Sold by Category"
)

plt.xlabel(
    "Category"
)

plt.ylabel(
    "Quantity Sold"
)

plt.xticks(
    rotation=30
)

plt.tight_layout()

plt.show()

region_revenue = (

    df.groupby("Region")["Revenue"]

      .sum()

      .sort_values(
          ascending=False
      )
)


plt.figure(figsize=(8, 6))

plt.bar(
    region_revenue.index,
    region_revenue.values
)

plt.title(
    "5. Revenue by Region"
)

plt.xlabel(
    "Region"
)

plt.ylabel(
    "Revenue (₹)"
)

plt.xticks(
    rotation=0
)

plt.tight_layout()

plt.show()


region_quantity = (

    df.groupby("Region")["Quantity"]

      .sum()

      .sort_values(
          ascending=False
      )
)


plt.figure(figsize=(8, 6))

plt.bar(
    region_quantity.index,
    region_quantity.values
)

plt.title(
    "6. Quantity Sold by Region"
)

plt.xlabel(
    "Region"
)

plt.ylabel(
    "Quantity Sold"
)

plt.xticks(
    rotation=0
)

plt.tight_layout()

plt.show()


plt.figure(figsize=(12, 6))

plt.plot(
    monthly_summary.index,
    monthly_summary["Total_Revenue"],
    marker="o"
)

plt.title(
    "7. Monthly Revenue Trend"
)

plt.xlabel(
    "Month"
)

plt.ylabel(
    "Revenue (₹)"
)

plt.xticks(
    rotation=45
)

plt.grid(
    True
)

plt.tight_layout()

plt.show()

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_summary.index,
    monthly_summary["Total_Quantity"],
    marker="o"
)

plt.title(
    "8. Monthly Quantity Trend"
)

plt.xlabel(
    "Month"
)

plt.ylabel(
    "Quantity Sold"
)

plt.xticks(
    rotation=45
)

plt.grid(
    True
)

plt.tight_layout()

plt.show()

plt.figure(figsize=(10, 6))

plt.hist(
    df["Price"],
    bins=10
)

plt.title(
    "9. Price Distribution"
)

plt.xlabel(
    "Price (₹)"
)

plt.ylabel(
    "Number of Orders"
)

plt.tight_layout()

plt.show()


plt.figure(figsize=(10, 6))

plt.scatter(
    df["Quantity"],
    df["Revenue"]
)

plt.title(
    "10. Quantity vs Revenue"
)

plt.xlabel(
    "Quantity"
)

plt.ylabel(
    "Revenue (₹)"
)

plt.grid(
    True
)

plt.tight_layout()

plt.show()

print("\n")
print("=" * 70)
print("FINAL PROJECT SUMMARY")
print("=" * 70)

print(
    f"Total Number of Records : {len(df)}"
)

print(
    f"Total Revenue           : ₹{total_revenue:,.2f}"
)

print(
    f"Average Revenue         : ₹{average_revenue:,.2f}"
)

print(
    f"Highest Revenue         : ₹{highest_revenue:,.2f}"
)

print(
    f"Lowest Revenue          : ₹{lowest_revenue:,.2f}"
)

print(
    f"Best-selling Product    : {best_product}"
)

print(
    f"Worst-selling Product   : {worst_product}"
)

print(
    f"Best Region             : {best_region}"
)

print(
    f"Lowest-performing Region: {lowest_region}"
)

df.to_csv(
    "sales_dataset_120_records.csv",
    index=False
)


print("\n")
print("=" * 70)
print("DATASET SAVED SUCCESSFULLY")
print("=" * 70)

print(
    "File Name: sales_dataset_120_records.csv"
)