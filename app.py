import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import timedelta

np.random.seed(42)
dates = pd.date_range(start="2025-01-01", end="2025-01-31")

data = pd.DataFrame({
    "date": np.repeat(dates, 20),  # 20 transactions per day
    "revenue": np.random.randint(100, 1000, size=len(dates) * 20),
    "gender": np.random.choice(["Male", "Female"], size=len(dates) * 20),
    "category": np.random.choice(["Electronics", "Clothing", "Home", "Beauty"], size=len(dates) * 20)
})

st.set_page_config(page_title="E-Commerce Dashboard", layout="wide")
st.title("📊 E-Commerce Revenue Dashboard")

col1, col2 = st.columns([1, 3])

with col2:
    filter_option = st.radio(
        "Select Date Range",
        ["Last 7 Days", "Entire Month"],
        horizontal=True
    )

# Filter Data
if filter_option == "Last 7 Days":
    max_date = data["date"].max()
    min_date = max_date - timedelta(days=6)
    filtered_data = data[(data["date"] >= min_date) & (data["date"] <= max_date)]
else:
    filtered_data = data

with col1:
    total_revenue = filtered_data["revenue"].sum()
    st.metric(label="💰 Total Revenue", value=f"${total_revenue:,.2f}")

# Bar Charts
col3, col4 = st.columns(2)

with col3:
    daily_revenue = filtered_data.groupby("date")["revenue"].sum().reset_index()
    bar_chart = px.bar(
        daily_revenue, 
        x="date", 
        y="revenue", 
        title="Revenue with Time"
    )
    st.plotly_chart(bar_chart, use_container_width=True)

with col4:
    stacked_data = filtered_data.groupby(["date", "gender"])["revenue"].sum().reset_index()
    stacked_chart = px.bar(
        stacked_data, 
        x="date", 
        y="revenue", 
        color="gender", 
        title="Revenue by Gender with Time",
        barmode="stack"
    )
    st.plotly_chart(stacked_chart, use_container_width=True)

# Pie Chart
category_revenue = filtered_data.groupby("category")["revenue"].sum().reset_index()
pie_chart = px.pie(
    category_revenue, 
    names="category", 
    values="revenue", 
    title="Revenue by Category"
)
st.plotly_chart(pie_chart, use_container_width=True)
