import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

st.title("📊 Pollution Analytics")

st.markdown(
    "Detailed analysis of pollution trends and AQI patterns"
)

import os
import sqlite3

# =========================
# DATABASE CONNECTION
# =========================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

db_path = os.path.join(
    BASE_DIR,
    "database",
    "aqi_database.db"
)

connection = sqlite3.connect(
    db_path
)

print("Database connected successfully!")

query = """
SELECT * FROM pollution_data
"""

df = pd.read_sql(query, connection)

cities = df['city'].unique()

selected_city = st.selectbox(
    "Select City",
    cities
)

filtered_df = df[
    df['city'] == selected_city
]

# Pollution Trend

st.subheader("📈 Pollution Trend Over Time")

daily_trend = (
    filtered_df
    .groupby('last_update')['pollutant_avg']
    .mean()
    .reset_index()
)

fig = px.line(
    daily_trend,
    x='last_update',
    y='pollutant_avg',
    title=f'{selected_city} Pollution Trend'
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Monthly Trend

st.subheader("📅 Monthly Pollution Trend")

monthly_trend = (
    filtered_df
    .groupby('month')['pollutant_avg']
    .mean()
    .reset_index()
)

fig2 = px.line(
    monthly_trend,
    x='month',
    y='pollutant_avg',
    markers=True,
    title='Monthly Pollution Trend'
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# AQI Distribution

st.subheader("🥧 AQI Category Distribution")

aqi_counts = (
    filtered_df['aqi_category']
    .value_counts()
)

fig3 = px.pie(
    values=aqi_counts.values,
    names=aqi_counts.index,
    title='AQI Distribution'
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# Pollutant Distribution

st.subheader("🏭 Pollutant Distribution")

pollutant_counts = (
    filtered_df['pollutant_id']
    .value_counts()
)

fig4 = px.bar(
    x=pollutant_counts.index,
    y=pollutant_counts.values,
    title='Pollutant Distribution'
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# Correlation Heatmap

st.subheader("🔥 Pollution Correlation Heatmap")

correlation = filtered_df[
    [
        'pollutant_min',
        'pollutant_max',
        'pollutant_avg'
    ]
].corr()

fig5, ax = plt.subplots(figsize=(8,5))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm',
    ax=ax
)

st.pyplot(fig5)

connection.close()