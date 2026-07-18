import streamlit as st
import pandas as pd

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="AI Business Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ----------------------------
# Load Dataset
# ----------------------------
df = pd.read_excel(r"C:\Users\mansh\Desktop\AI_Business_Analytics\data\Cleaned_Superstore.xlsx")

# ----------------------------
# Title
# ----------------------------
st.title("📊 AI Business Analytics Dashboard")
st.write("Business Analysis using Python, Pandas and Streamlit")

# ----------------------------
# Sidebar Filter
# ----------------------------
st.sidebar.header("Filter Data")

region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + list(df["Region"].dropna().unique())
)

if region != "All":
    filtered_df = df[df["Region"] == region]
else:
    filtered_df = df

# ----------------------------
# KPI Cards
# ----------------------------
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer Name"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", total_orders)
col4.metric("Total Customers", total_customers)

st.divider()

# ----------------------------
# Dataset
# ----------------------------
st.subheader("Dataset")
st.dataframe(filtered_df)

# ----------------------------
# Sales by Category
# ----------------------------
st.subheader("Sales by Category")

sales_category = filtered_df.groupby("Category")["Sales"].sum()

st.bar_chart(sales_category)

# ----------------------------
# Profit by Category
# ----------------------------
st.subheader("Profit by Category")

profit_category = filtered_df.groupby("Category")["Profit"].sum()

st.bar_chart(profit_category)

# ----------------------------
# Sales by Region
# ----------------------------
st.subheader("Sales by Region")

sales_region = filtered_df.groupby("Region")["Sales"].sum()

st.bar_chart(sales_region)

# ----------------------------
# Top 10 Customers
# ----------------------------
st.subheader("Top 10 Customers")

top_customers = (
    filtered_df.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_customers)

# ----------------------------
# Top 10 Products
# ----------------------------
st.subheader("Top 10 Products")

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_products)

# ----------------------------
# Monthly Sales Trend
# ----------------------------
st.subheader("Monthly Sales Trend")

filtered_df = filtered_df.copy()
filtered_df["Order Date"] = pd.to_datetime(filtered_df["Order Date"])
filtered_df["Month"] = filtered_df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = filtered_df.groupby("Month")["Sales"].sum()

st.line_chart(monthly_sales)

# ----------------------------
# Footer
# ----------------------------
st.success("✅ Dashboard Loaded Successfully!")