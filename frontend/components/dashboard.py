import streamlit as st


def show_dashboard(data):

    st.header("📊 Dataset Dashboard")

    kpi = data["kpis"]

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Rows", kpi["rows"])
    c2.metric("Columns", kpi["columns"])
    c3.metric("Numeric", kpi["numeric_columns"])
    c4.metric("Category", kpi["categorical_columns"])
    c5.metric("Missing", kpi["missing_values"])

    st.subheader("Preview")

    st.dataframe(data["preview"])