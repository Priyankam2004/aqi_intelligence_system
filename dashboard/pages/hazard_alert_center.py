import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# =========================
# PAGE TITLE
# =========================

st.title("🚨 Hazard Alert Center")

st.markdown(
    "Real-time hazardous AQI monitoring and alert intelligence system"
)

# =========================
# DATABASE CONNECTION
# =========================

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
SELECT *
FROM pollution_data
"""

df = pd.read_sql(query, connection)

# =========================
# FILTER HAZARDOUS DATA
# =========================

hazardous_data = df[
    df['hazard_alert'] == 1
]

# =========================
# KPI CARDS
# =========================

total_alerts = hazardous_data.shape[0]

affected_cities = hazardous_data['city'].nunique()

max_aqi = hazardous_data['pollutant_avg'].max()

avg_aqi = round(
    hazardous_data['pollutant_avg'].mean(),
    2
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Alerts",
    total_alerts
)

col2.metric(
    "Affected Cities",
    affected_cities
)

col3.metric(
    "Maximum AQI",
    max_aqi
)

col4.metric(
    "Average Hazard AQI",
    avg_aqi
)

st.markdown("---")

# =========================
# ALERT TABLE
# =========================

st.subheader("🚨 Hazardous AQI Records")

st.dataframe(
    hazardous_data[
        [
            'city',
            'pollutant_id',
            'pollutant_avg',
            'aqi_category',
            'health_advice'
        ]
    ]
)

# =========================
# TOP ALERT CITIES
# =========================

st.subheader("🏙 Most Affected Cities")

alert_counts = (
    hazardous_data
    .groupby('city')
    .size()
    .sort_values(ascending=False)
    .head(10)
)

fig = px.bar(
    x=alert_counts.values,
    y=alert_counts.index,
    orientation='h',
    title='Cities with Highest Hazard Alerts'
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================
# ALERT SEVERITY
# =========================

st.subheader("⚠ Alert Severity Analysis")

def severity(aqi):

    if aqi > 400:
        return "Extreme"

    elif aqi > 350:
        return "High"

    else:
        return "Moderate"

hazardous_data['severity'] = hazardous_data[
    'pollutant_avg'
].apply(severity)

severity_counts = hazardous_data[
    'severity'
].value_counts()

fig2 = px.pie(
    values=severity_counts.values,
    names=severity_counts.index,
    title='Hazard Severity Levels'
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# =========================
# HEALTH WARNING
# =========================

st.error(
    "⚠ Severe air pollution detected. Outdoor activities should be minimized."
)

# =========================
# CLOSE CONNECTION
# =========================

connection.close()