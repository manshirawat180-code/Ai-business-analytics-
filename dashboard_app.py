from ai_analyst import analyze_question
from ml_model import predict_sales
from utils import dataset_info, create_month_column
from filters import create_filters
from charts import create_charts

import streamlit as st
import pandas as pd
import plotly.express as px
import os

from dotenv import load_dotenv
from groq import Groq

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI Business Analytics Platform",
    page_icon="📊",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.main {
    background: #F5F7FA;
}

/* KPI cards */
[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #E5E7EB;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

/* KPI label */
[data-testid="stMetricLabel"] {
    color: black !important;
    font-weight: 600;
}

/* KPI value */
[data-testid="stMetricValue"] {
    color: black !important;
    font-weight: 700;
}

/* Buttons */
.stButton > button {
    width: 100%;
    background: #0F62FE;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px;
}

.stButton > button:hover {
    background: #0043CE;
}

.stDownloadButton > button {
    width: 100%;
    background: #198754;
    color: white;
    border-radius: 8px;
    border: none;
}

h1, h2, h3 {
    color: #0F62FE;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD API
# =====================================================

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# =====================================================
# AI CHAT
# =====================================================

def ask_ai(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    return response.choices[0].message.content

# =====================================================
# TITLE
# =====================================================

st.title("📊 AI Business Analytics Platform")
st.markdown("Upload any Excel dataset and get interactive dashboards, AI insights, and ML predictions.")
st.markdown("---")

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("📂 Upload Excel Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Choose Excel File",
    type=["xlsx"]
)

if uploaded_file is None:
    st.info("👈 Upload an Excel file to begin.")
    st.stop()

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_excel(uploaded_file)
df.columns = df.columns.str.strip()
df = create_month_column(df)

# =====================================================
# DATASET INFO
# =====================================================

info = dataset_info(df)

st.sidebar.markdown("## 📋 Dataset Info")
st.sidebar.write(f"Rows: **{info['Rows']}**")
st.sidebar.write(f"Columns: **{info['Columns']}**")

# =====================================================
# FILTERS
# =====================================================

filtered_df = create_filters(df)

# =====================================================
# NAVIGATION
# =====================================================

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "🤖 AI Analyst",
        "📈 Sales Prediction",
        "📄 About"
    ]
)

# =====================================================
# DASHBOARD
# =====================================================

if page == "🏠 Dashboard":

    st.header("📊 Business Dashboard")

    numeric_cols = filtered_df.select_dtypes(include="number").columns.tolist()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📄 Rows", len(filtered_df))
    col2.metric("📑 Columns", len(filtered_df.columns))

    if len(numeric_cols) >= 1:
        col3.metric(
            f"Σ {numeric_cols[0]}",
            f"{filtered_df[numeric_cols[0]].sum():,.2f}"
        )
    else:
        col3.metric("Σ Value", "-")

    if len(numeric_cols) >= 2:
        col4.metric(
            f"Avg {numeric_cols[1]}",
            f"{filtered_df[numeric_cols[1]].mean():,.2f}"
        )
    else:
        col4.metric("Average", "-")

    st.markdown("---")

    # Dynamic charts
    create_charts(filtered_df)

    st.markdown("---")

    # Dataset preview
    st.subheader("📄 Dataset Preview")
    st.dataframe(filtered_df, use_container_width=True)

    st.markdown("---")

    # Download CSV
    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download Filtered Dataset",
        csv,
        file_name="filtered_dataset.csv",
        mime="text/csv"
    )

# =====================================================
# AI BUSINESS ANALYST
# =====================================================

if page == "🤖 AI Analyst":

    st.header("🤖 Universal AI Data Analyst")

    question = st.text_input(
        "Ask anything about your uploaded dataset"
    )

    if st.button("Analyze"):

        if question.strip() == "":

            st.warning("Please enter a question.")

        else:

            with st.spinner("AI is analyzing your data..."):

                answer = analyze_question(
                    question,
                    filtered_df
                )

            st.subheader("📋 Result")

            # ----------------------------
            # DataFrame
            # ----------------------------

            if isinstance(answer, pd.DataFrame):

                st.dataframe(
                    answer,
                    use_container_width=True
                )

                if len(answer.select_dtypes(include="number").columns):

                    st.bar_chart(
                        answer.select_dtypes(
                            include="number"
                        )
                    )

                explain = ask_ai(
                    f"""
Explain this dataframe.

{answer.to_string()}

Give business insights.
"""
                )

                st.subheader("🤖 AI Insights")

                st.success(explain)

            # ----------------------------
            # Series
            # ----------------------------

            elif isinstance(answer, pd.Series):

                st.dataframe(answer)

                chart = answer.reset_index()

                chart.columns = [
                    "Category",
                    "Value"
                ]

                st.bar_chart(
                    chart.set_index("Category")
                )

                explain = ask_ai(
                    f"""
Explain this result.

{answer.to_string()}

Give insights.
"""
                )

                st.subheader("🤖 AI Insights")

                st.success(explain)

            # ----------------------------
            # Normal Text
            # ----------------------------

            else:

                st.success(answer)

                explain = ask_ai(
                    f"""
Question:

{question}

Answer:

{answer}

Explain professionally.
"""
                )

                st.subheader("🤖 AI Insights")

                st.success(explain)

            report = f"""
Universal AI Report

Question

{question}

---------------------------------

Answer

{answer}

---------------------------------

Insights

{explain}
"""

            st.download_button(

                "📄 Download Report",

                report,

                file_name="AI_Report.txt",

                mime="text/plain"

            )

            # =====================================
            # AI FALLBACK
            # =====================================

            if isinstance(answer, str) and answer == "AI_FALLBACK":

                preview = filtered_df.head(25).to_markdown()

                summary = filtered_df.describe(
                    include="all"
                ).to_markdown()

                columns = ", ".join(filtered_df.columns)

                prompt = f"""
You are an Expert Data Analyst.

Dataset Columns:

{columns}

Dataset Summary:

{summary}

Dataset Preview:

{preview}

Question:

{question}

Instructions:

1. Analyze ONLY the uploaded dataset.

2. Automatically identify whether this is

- Sales
- Gaming
- Healthcare
- Education
- HR
- Finance
- Sports
- Inventory
- Ecommerce
- Manufacturing

or any other domain.

3. Give:

- Direct Answer

- Key Insights

- Business Recommendations

Keep the answer professional.
"""

                response = ask_ai(prompt)

                st.subheader("🤖 AI Analysis")

                st.success(response)

                report = f"""
AI REPORT

Question:

{question}

------------------------------------

{response}
"""

                st.download_button(
                    "📄 Download AI Report",
                    report,
                    file_name="AI_Report.txt",
                    mime="text/plain"
                )

            # =====================================
            # PANDAS RESULT
            # =====================================

            else:

                st.subheader("📋 Result")
                answer = analyze_question(
                    question,
                    filtered_df
                )

                if isinstance(answer, pd.Series):

                    st.dataframe(answer)

                    chart_df = answer.reset_index()

                    chart_df.columns = [
                        "Category",
                        "Value"
                    ]

                    st.bar_chart(
                        chart_df.set_index("Category")
                    )

                    insights = ask_ai(
                        f"""
Analyze this table.

{answer.to_string()}

Give business insights and recommendations.
"""
                    )

                elif isinstance(answer, pd.DataFrame):

                    st.dataframe(answer)

                    if len(answer.columns) >= 2:

                        try:

                            temp = answer.select_dtypes(
                                include="number"
                            )

                            if len(temp.columns):

                                st.bar_chart(temp)

                        except:

                            pass

                    insights = ask_ai(
                        f"""
Analyze this dataframe.

{answer.to_string()}

Give professional insights.
"""
                    )

                else:

                    st.success(answer)

                    insights = ask_ai(
                        f"""
Question:

{question}

Answer:

{answer}

Explain professionally.

Give recommendations.
"""
                    )

                st.subheader("🤖 AI Insights")

                st.info(insights)

                report = f"""
UNIVERSAL AI REPORT

==================================

Question

{question}

==================================

Answer

{answer}

==================================

Insights

{insights}
"""

                st.download_button(
                    "📄 Download AI Report",
                    report,
                    file_name="Universal_AI_Report.txt",
                    mime="text/plain"
                )

        

            report = f"""
AI BUSINESS REPORT

====================================

Question:
{question}

====================================

Result:
{answer}

====================================

AI Insights:
{insights}
"""

            st.download_button(
                "📄 Download AI Report",
                report,
                file_name="AI_Report.txt",
                mime="text/plain"
            )

# =====================================================
# SALES PREDICTION
# =====================================================

if page == "📈 Sales Prediction":

    st.header("📈 Machine Learning Sales Prediction")

    st.markdown("Predict sales using three numeric inputs from your dataset.")

    numeric_cols = filtered_df.select_dtypes(include="number").columns.tolist()

    if len(numeric_cols) < 3:

        st.warning("Dataset needs at least **3 numeric columns** for prediction.")

    else:

        col1, col2, col3 = st.columns(3)

        with col1:
            value1 = st.number_input(
                numeric_cols[0],
                value=float(filtered_df[numeric_cols[0]].mean())
            )

        with col2:
            value2 = st.number_input(
                numeric_cols[1],
                value=float(filtered_df[numeric_cols[1]].mean())
            )

        with col3:
            value3 = st.number_input(
                numeric_cols[2],
                value=float(filtered_df[numeric_cols[2]].mean())
            )

        if st.button("Predict Sales"):

            input_df = pd.DataFrame({
                "Discount": [value1],
                "Quantity": [value2],
                "Profit": [value3]
            })

            try:

                prediction = predict_sales(input_df)

                st.success(f"💰 Predicted Sales: **${prediction:,.2f}**")

                explanation = ask_ai(f"""
Predicted Sales: {prediction}

Explain:
1. What this prediction means.
2. Whether it is good or bad.
3. How the business can improve sales.
""")

                st.subheader("🤖 AI Explanation")
                st.write(explanation)

            except Exception as e:

                st.error(f"Prediction failed: {e}")

# =====================================================
# ABOUT
# =====================================================

if page == "📄 About":

    st.header("📄 About This Project")

    st.markdown("""
## AI Business Analytics Platform

A complete AI-powered business analytics dashboard built with **Python, Streamlit, Machine Learning, and Groq AI**.

### 🚀 Features

- Upload any Excel dataset
- Dynamic Filters
- Interactive Charts
- AI Business Analyst
- Machine Learning Sales Prediction
- Download CSV
- Download AI Reports

### 🛠 Technologies

- Python
- Streamlit
- Pandas
- Plotly
- Scikit-Learn
- Joblib
- Groq AI
- OpenPyXL

### 👩‍💻 Developed By

**Manshi Rawat**

B.Com (Hons.) | AI & Data Analytics Enthusiast
""")

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")
st.caption("© 2026 AI Business Analytics Platform | Powered by Streamlit + Groq")