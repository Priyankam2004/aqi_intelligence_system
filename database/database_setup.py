
import pandas as pd
import sqlite3

# =========================
# LOAD CLEANED DATASET
# =========================

df = pd.read_csv(
    "../data/processed/cleaned_pollution_data.csv"
)

print("Dataset loaded successfully!")

# =========================
# CREATE SQLITE CONNECTION
# =========================

connection = sqlite3.connect(
    "aqi_database.db"
)

print("Database connected successfully!")

# =========================
# STORE DATA INTO DATABASE
# =========================

df.to_sql(
    "pollution_data",
    connection,
    if_exists="replace",
    index=False
)

print("Data inserted into database successfully!")

# =========================
# VERIFY DATA
# =========================

query = """
SELECT *
FROM pollution_data
LIMIT 5
"""

result = pd.read_sql(query, connection)

print(result)

# =========================
# ANALYTICAL SQL QUERY
# TOP POLLUTED CITIES
# =========================

top_cities_query = """
SELECT city,
AVG(pollutant_avg) AS avg_pollution
FROM pollution_data
GROUP BY city
ORDER BY avg_pollution DESC
LIMIT 10
"""

top_cities = pd.read_sql(
    top_cities_query,
    connection
)

print("\nTop Polluted Cities:\n")
print(top_cities)

# =========================
# HAZARD ALERT QUERY
# =========================

hazard_query = """
SELECT city,
COUNT(*) AS hazard_alerts
FROM pollution_data
WHERE hazard_alert = 1
GROUP BY city
ORDER BY hazard_alerts DESC
"""

hazard_results = pd.read_sql(
    hazard_query,
    connection
)

print("\nHazard Alert Analysis:\n")
print(hazard_results)

# =========================
# MONTHLY TREND QUERY
# =========================

monthly_query = """
SELECT month,
AVG(pollutant_avg) AS avg_pollution
FROM pollution_data
GROUP BY month
ORDER BY month
"""

monthly_results = pd.read_sql(
    monthly_query,
    connection
)

print("\nMonthly Pollution Trend:\n")
print(monthly_results)

# =========================
# CLOSE CONNECTION
# =========================

connection.close()

print("\nDatabase connection closed!")

