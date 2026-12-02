
import pandas as pd
import os

# Load Dataset
df = pd.read_csv("Dataset/sales_data.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Descriptive Statistics
print("\nDescriptive Statistics:")
print((df.describe()))

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate Values
print("\nDuplicate Values:")
print(df.duplicated().sum())

import matplotlib.pyplot as plt

# Product-wise Sales
product_sales = df.groupby("Product")["Price"].sum()

plt.figure(figsize=(8, 5))
product_sales.plot(kind="bar")
plt.title("Product-wise Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("Output/product_sales.png")
plt.show()

# Sales Distribution
plt.figure(figsize=(8, 5))
df["Price"].plot(kind="hist", bins=5)
plt.title("Sales Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("Output/sales_distribution.png")
plt.show()

# Correlation Analysis
print("\nCorrelation Analysis:")
print(df.select_dtypes(include="number").corr())

# Outlier Detection
print("\nOutlier Detection:")

for column in df.select_dtypes(include="number").columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    outliers = df[
        (df[column] < Q1 - 1.5 * IQR) |
        (df[column] > Q3 + 1.5 * IQR)
    ]

    print(column, "Outliers:", len(outliers))

    # Business Analysis

print("\nBusiness Analysis:")

# Total Orders
print("Total Orders:", df["Order_ID"].count())

# Average Price
print("Average Price:", df["Price"].mean())

# Product-wise Average Price
print("\nProduct-wise Average Price:")
print(df.groupby("Product")["Price"].mean())

# Standardize City Names
df["City"] = df["City"].str.strip().str.title()

# City-wise Orders
print("\nCity-wise Orders:")
print(df["City"].value_counts())

# Most Ordered Product
print("\nMost Ordered Product:")
print(df["Product"].value_counts().idxmax())