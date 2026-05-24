import streamlit as st
import pandas as pd
import sqlite3
from prophet import Prophet
import plotly.express as px

# =========================
# PAGE TITLE
# =========================

st.title("🔮 Forecast Intelligence")

st.markdown(
    "Machine Learning based AQI Forecasting System"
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
SELECT * FROM pollution_data
"""

df = pd.read_sql(query, connection)

# =========================
# DATETIME CONVERSION
# =========================

df['last_update'] = pd.to_datetime(
    df['last_update'],
    errors='coerce'
)

# =========================
# REMOVE INVALID ROWS
# =========================

df = df.dropna(
    subset=['last_update', 'pollutant_avg']
)

# =========================
# CREATE FORECAST DATAFRAME
# =========================

forecast_data = (
    df.groupby('last_update')['pollutant_avg']
    .mean()
    .reset_index()
)

forecast_data.columns = ['ds', 'y']

# =========================
# REMOVE NULLS
# =========================

forecast_data = forecast_data.dropna()

forecast_data = forecast_data[
    forecast_data['y'] > 0
]

# =========================
# DEBUG INFORMATION
# =========================

st.subheader("Forecast Dataset Preview")

st.dataframe(
    forecast_data.head()
)

st.write(
    "Total Rows:",
    len(forecast_data)
)

# =========================
# SAFETY CHECK
# =========================

if len(forecast_data) < 2:

    st.error(
        "Not enough valid data available for forecasting."
    )

    st.stop()

# =========================
# TRAIN PROPHET MODEL
# =========================

model = Prophet()

model.fit(forecast_data)

# =========================
# CREATE FUTURE DATES
# =========================

future = model.make_future_dataframe(
    periods=7
)

# =========================
# GENERATE FORECAST
# =========================

forecast = model.predict(future)

# =========================
# FORECAST VISUALIZATION
# =========================

fig = px.line(
    forecast,
    x='ds',
    y='yhat',
    title='Predicted AQI Trend'
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================
# FORECAST TABLE
# =========================

st.subheader("Forecast Data")

st.dataframe(
    forecast[
        ['ds', 'yhat', 'yhat_lower', 'yhat_upper']
    ].tail(7)
)

# =========================
# ALERT MESSAGE
# =========================

st.warning(
    "⚠ Pollution levels may increase in upcoming days. Monitor AQI regularly."
)

# =========================
# CLOSE DATABASE
# =========================

connection.close()