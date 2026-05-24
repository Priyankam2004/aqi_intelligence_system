import streamlit as st
import pandas as pd
import sqlite3
import folium
from streamlit_folium import folium_static

# =========================
# PAGE TITLE
# =========================

st.title("🌍 Pollution Heatmap")

st.markdown(
    "Geospatial visualization of AQI levels across cities"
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

df = pd.read_sql(
    query,
    connection
)

# =========================
# CLEAN LOCATION DATA
# =========================

df = df.dropna(
    subset=['latitude', 'longitude']
)

# =========================
# CREATE MAP
# =========================

m = folium.Map(
    location=[20.5937, 78.9629],
    zoom_start=5
)

# =========================
# ADD CITY MARKERS
# =========================

for _, row in df.iterrows():

    color = "green"

    if row['aqi_category'] == "Moderate":
        color = "orange"

    elif row['aqi_category'] == "Poor":
        color = "red"

    elif row['aqi_category'] == "Very Poor":
        color = "darkred"

    elif row['aqi_category'] == "Hazardous":
        color = "black"

    folium.CircleMarker(
        location=[
            row['latitude'],
            row['longitude']
        ],
        radius=6,
        popup=(
            f"""
            City: {row['city']} <br>
            AQI: {row['pollutant_avg']} <br>
            Category: {row['aqi_category']}
            """
        ),
        color=color,
        fill=True,
        fill_color=color,
        fill_opacity=0.7
    ).add_to(m)

# =========================
# DISPLAY MAP
# =========================

folium_static(
    m,
    width=1200,
    height=600
)

# =========================
# CLOSE CONNECTION
# =========================

connection.close()