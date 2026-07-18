import streamlit as st
import plotly.express as px


def create_charts(df):

    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()

    if len(numeric_cols) == 0:
        st.warning("No numeric columns available for charts.")
        return

    # -----------------------------
    # BAR CHART
    # -----------------------------
    if len(categorical_cols) > 0:

        st.subheader("📊 Bar Chart")

        category = st.selectbox(
            "Select Category",
            categorical_cols,
            key="bar_category"
        )

        value = st.selectbox(
            "Select Numeric Column",
            numeric_cols,
            key="bar_value"
        )

        chart = (
            df.groupby(category)[value]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            chart,
            x=category,
            y=value,
            color=category,
            title=f"{value} by {category}"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -----------------------------
    # PIE CHART
    # -----------------------------
    if len(categorical_cols) > 0:

        st.subheader("🥧 Pie Chart")

        category = st.selectbox(
            "Pie Category",
            categorical_cols,
            key="pie_category"
        )

        value = st.selectbox(
            "Pie Value",
            numeric_cols,
            key="pie_value"
        )

        chart = (
            df.groupby(category)[value]
            .sum()
            .reset_index()
        )

        fig = px.pie(
            chart,
            names=category,
            values=value,
            title=f"{value} Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -----------------------------
    # LINE CHART
    # -----------------------------
    st.subheader("📈 Line Chart")

    x_axis = st.selectbox(
        "X Axis",
        df.columns,
        key="line_x"
    )

    y_axis = st.selectbox(
        "Y Axis",
        numeric_cols,
        key="line_y"
    )

    fig = px.line(
        df,
        x=x_axis,
        y=y_axis,
        markers=True,
        title=f"{y_axis} Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

    # -----------------------------
    # SCATTER
    # -----------------------------
    if len(numeric_cols) >= 2:

        st.subheader("📍 Scatter Plot")

        x = st.selectbox(
            "Scatter X",
            numeric_cols,
            key="scatter_x"
        )

        y = st.selectbox(
            "Scatter Y",
            numeric_cols,
            key="scatter_y"
        )

        fig = px.scatter(
            df,
            x=x,
            y=y,
            title=f"{y} vs {x}"
        )

        st.plotly_chart(fig, use_container_width=True)