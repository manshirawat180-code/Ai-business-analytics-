import streamlit as st


def create_filters(df):

    filtered_df = df.copy()

    st.sidebar.header("🎛 Dynamic Filters")

    object_columns = df.select_dtypes(include=["object"]).columns

    selected_filters = {}

    for column in object_columns:

        unique_values = sorted(df[column].dropna().unique())

        # Don't create filters with too many values
        if len(unique_values) <= 50:

            selected = st.sidebar.multiselect(
                column,
                options=unique_values,
                default=unique_values
            )

            selected_filters[column] = selected

            filtered_df = filtered_df[
                filtered_df[column].isin(selected)
            ]

    return filtered_df