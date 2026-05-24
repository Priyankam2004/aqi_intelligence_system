import streamlit as st
import pandas as pd
import sqlite3

st.title("🏥 Health Advisory")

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
SELECT city,
aqi_category,
health_advice
FROM pollution_data
"""

df = pd.read_sql(query, connection)

st.subheader("Health Recommendations")

st.dataframe(df)

st.info(
    "Avoid outdoor exposure during hazardous AQI conditions."
)

connection.close()