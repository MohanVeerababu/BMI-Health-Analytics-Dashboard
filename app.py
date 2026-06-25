import streamlit as st

from src.data_processing import load_data
from src.visualizations import (
    bmi_category_pie,
    gender_bmi_bar,
    bmi_histogram
)

st.set_page_config(
    page_title="BMI Health Analytics Dashboard",
    layout="wide"
)

st.title("🏥 BMI Health Analytics Dashboard")

df = load_data(
    "data/health_data.csv"
)

# KPI Metrics

total_users = len(df)
avg_bmi = round(df["BMI"].mean(), 2)

underweight = len(
    df[df["Category"] == "Underweight"]
)

obese = len(
    df[df["Category"] == "Obese"]
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Users",
    total_users
)

col2.metric(
    "Average BMI",
    avg_bmi
)

col3.metric(
    "Underweight",
    underweight
)

col4.metric(
    "Obese",
    obese
)

st.divider()

# Charts

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        bmi_category_pie(df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        gender_bmi_bar(df),
        use_container_width=True
    )

st.plotly_chart(
    bmi_histogram(df),
    use_container_width=True
)

st.divider()

st.subheader("Health Dataset")

st.dataframe(
    df,
    use_container_width=True
)