# ==========================================================
# AI Business Analytics & Forecasting Platform
# PHASE 2 - Data Analysis & Exploratory Data Analysis (EDA)
# ==========================================================


# Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# ----------------------------------------------------------
# Load Dataset
# ----------------------------------------------------------

df = pd.read_excel(
    r"C:\Users\mansh\Desktop\AI_Business_Analytics\data\Sample - Superstore book.xls"
)


# Display First 5 Rows

print("First 5 Rows:")
print(df.head())


# ----------------------------------------------------------
# Dataset Overview
# ----------------------------------------------------------

print("\nDataset Shape:")
print(df.shape)


print("\nDataset Information:")
df.info()


print("\nColumn Names:")
print(df.columns)


print("\nData Types:")
print(df.dtypes)


# ----------------------------------------------------------
# Missing Values Check
# ----------------------------------------------------------

print("\nMissing Values:")
print(df.isnull().sum())


# ----------------------------------------------------------
# Statistical Summary
# ----------------------------------------------------------

print("\nStatistical Summary:")
print(df.describe())


# ----------------------------------------------------------
# Business Metrics
# ----------------------------------------------------------

total_sales = df["Sales"].sum()

total_profit = df["Profit"].sum()

total_quantity = df["Quantity"].sum()


print("Total Sales:", total_sales)

print("Total Profit:", total_profit)

print("Total Quantity Sold:", total_quantity)



# ----------------------------------------------------------
# Category Wise Analysis
# ----------------------------------------------------------

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)


print("\nCategory Wise Sales:")
print(category_sales)


# Visualization

plt.figure(figsize=(8,5))

category_sales.plot(
    kind="bar"
)

plt.title(
    "Sales by Category"
)

plt.xlabel(
    "Category"
)

plt.ylabel(
    "Sales"
)

plt.show()



# ----------------------------------------------------------
# Sub Category Analysis
# ----------------------------------------------------------

sub_category_sales = (
    df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)


print("\nTop Sub Categories:")
print(sub_category_sales.head(10))


plt.figure(figsize=(10,5))

sub_category_sales.head(10).plot(
    kind="bar"
)

plt.title(
    "Top 10 Sub Categories by Sales"
)

plt.show()



# ----------------------------------------------------------
# Region Analysis
# ----------------------------------------------------------

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)


print("\nRegion Wise Sales:")
print(region_sales)


plt.figure(figsize=(8,5))

region_sales.plot(
    kind="bar"
)

plt.title(
    "Sales by Region"
)

plt.show()



# ----------------------------------------------------------
# Top Products
# ----------------------------------------------------------

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
)


print("\nTop 10 Products:")
print(top_products.head(10))



# ----------------------------------------------------------
# Correlation Analysis
# ----------------------------------------------------------

plt.figure(figsize=(8,5))

sns.heatmap(
    df.select_dtypes(include="number").corr(),
    annot=True
)

plt.title(
    "Correlation Heatmap"
)

plt.show()



# ----------------------------------------------------------
# Final Dataset Check
# ----------------------------------------------------------

print("\nPhase 2 Completed Successfully ✅")