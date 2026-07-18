import pandas as pd


# -----------------------------
# Check if a column exists
# -----------------------------
def column_exists(df, column):
    return column in df.columns


# -----------------------------
# Get numeric columns
# -----------------------------
def get_numeric_columns(df):
    return df.select_dtypes(include=["number"]).columns.tolist()


# -----------------------------
# Get categorical columns
# -----------------------------
def get_categorical_columns(df):
    return df.select_dtypes(include=["object"]).columns.tolist()


# -----------------------------
# Get date columns
# -----------------------------
def get_date_columns(df):
    date_cols = []

    for col in df.columns:
        try:
            pd.to_datetime(df[col])
            date_cols.append(col)
        except:
            pass

    return date_cols


# -----------------------------
# Create Month Column
# -----------------------------
def create_month_column(df):

    if "Order Date" in df.columns:

        df["Order Date"] = pd.to_datetime(df["Order Date"])

        df["Month"] = df["Order Date"].dt.strftime("%b")

    return df


# -----------------------------
# Dataset Information
# -----------------------------
def dataset_info(df):

    return {

        "Rows": len(df),

        "Columns": len(df.columns),

        "Column Names": df.columns.tolist()

    }