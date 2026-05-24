import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import os


# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Air Quality Intelligence Platform",
    layout="wide"
)

# =========================
# TITLE
# =========================

st.title("🚨 Air Quality Intelligence Platform")

st.markdown(
    "Environmental Analytics, Hazard Alerts, Forecasting & Intelligence Dashboard"
)

# =========================
# DATABASE CONNECTION
# =========================

# DATABASE CONNECTION
# =========================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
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

query = """
SELECT * FROM pollution_data
"""

df = pd.read_sql(query, connection)

# =========================
# KPI CARDS
# =========================

avg_pollution = round(
    df['pollutant_avg'].mean(),
    2
)

max_pollution = round(
    df['pollutant_avg'].max(),
    2
)

hazard_alerts = df[
    df['hazard_alert'] == 1
].shape[0]

total_cities = df['city'].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Pollution",
    avg_pollution
)

col2.metric(
    "Maximum Pollution",
    max_pollution
)

col3.metric(
    "Hazard Alerts",
    hazard_alerts
)

col4.metric(
    "Total Cities",
    total_cities
)

st.markdown("---")

# =========================
# TOP POLLUTED CITIES
# =========================

st.subheader("🏙 Top 10 Most Polluted Cities")

top_cities = (
    df.groupby('city')['pollutant_avg']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

fig = px.bar(
    x=top_cities.values,
    y=top_cities.index,
    orientation='h',
    title='Top 10 Most Polluted Cities',
    labels={
        'x': 'Average Pollution',
        'y': 'City'
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================
# AQI CATEGORY DISTRIBUTION
# =========================

st.subheader("🥧 AQI Category Distribution")

aqi_counts = df['aqi_category'].value_counts()

fig2 = px.pie(
    values=aqi_counts.values,
    names=aqi_counts.index,
    title='AQI Category Distribution'
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# =========================
# POLLUTION TREND ANALYSIS
# =========================

st.subheader("📈 Pollution Trend Over Time")

daily_trend = (
    df.groupby('last_update')['pollutant_avg']
    .mean()
    .reset_index()
)

fig3 = px.line(
    daily_trend,
    x='last_update',
    y='pollutant_avg',
    title='Pollution Trend Over Time'
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# =========================
# HAZARD ALERT SUMMARY
# =========================

st.subheader("🚨 Hazard Alert Summary")

hazard_summary = (
    df[df['hazard_alert'] == 1]
    .groupby('city')
    .size()
    .sort_values(ascending=False)
    .head(10)
)

fig4 = px.bar(
    x=hazard_summary.values,
    y=hazard_summary.index,
    orientation='h',
    title='Cities with Highest Hazard Alerts'
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# =========================
# INSIGHT BOX
# =========================

most_polluted_city = top_cities.index[0]

st.info(
    f"📌 {most_polluted_city} currently has the highest average pollution level in the dataset."
)

# =========================
# FOOTER
# =========================

st.markdown("---")

st.markdown(
    "Built using Python, Streamlit, Plotly, SQLite, Prophet & Folium"
)

connection.close()