import pandas as pd
import sqlite3

# =========================
# LOAD RAW DATA
# =========================

df = pd.read_csv(
    "../raw/pollution_data.csv"
)

print("Raw dataset loaded successfully!")

# =========================
# HANDLE MISSING VALUES
# =========================

df['pollutant_avg'] = df['pollutant_avg'].fillna(
    df['pollutant_avg'].median()
)

df['pollutant_min'] = df['pollutant_min'].fillna(
    df['pollutant_min'].median()
)

df['pollutant_max'] = df['pollutant_max'].fillna(
    df['pollutant_max'].median()
)

print("Missing values handled successfully!")

# =========================
# REMOVE DUPLICATES
# =========================

df.drop_duplicates(inplace=True)

print("Duplicates removed successfully!")

# =========================
# CONVERT DATETIME COLUMN
# =========================

df['last_update'] = pd.to_datetime(
    df['last_update'],
    dayfirst=True
)

print("Datetime conversion completed!")

# =========================
# CREATE TIME FEATURES
# =========================

df['year'] = df['last_update'].dt.year
df['month'] = df['last_update'].dt.month
df['day'] = df['last_update'].dt.day
df['hour'] = df['last_update'].dt.hour
df['weekday'] = df['last_update'].dt.day_name()

print("Time features created successfully!")

# =========================
# AQI CATEGORY FEATURE
# =========================

def classify_air_quality(value):

    if value <= 50:
        return "Good"

    elif value <= 100:
        return "Moderate"

    elif value <= 200:
        return "Poor"

    elif value <= 300:
        return "Very Poor"

    else:
        return "Hazardous"


df['aqi_category'] = df['pollutant_avg'].apply(
    classify_air_quality
)

print("AQI category feature created!")

# =========================
# HAZARD ALERT FEATURE
# =========================

df['hazard_alert'] = df['pollutant_avg'].apply(
    lambda x: 1 if x > 300 else 0
)

print("Hazard alert feature created!")

# =========================
# HEALTH ADVICE FEATURE
# =========================

def health_advice(category):

    if category == "Good":
        return "Air quality is safe"

    elif category == "Moderate":
        return "Sensitive groups should reduce outdoor activity"

    elif category == "Poor":
        return "Wear mask outdoors"

    elif category == "Very Poor":
        return "Avoid prolonged outdoor exposure"

    else:
        return "Stay indoors and avoid outdoor activity"


df['health_advice'] = df['aqi_category'].apply(
    health_advice
)

print("Health advice feature created!")

# =========================
# SAVE CLEANED DATASET
# =========================

df.to_csv(
    "../processed/cleaned_pollution_data.csv",
    index=False
)

print("Processed dataset saved successfully!")

# =========================
# CREATE SQLITE DATABASE
# =========================

connection = sqlite3.connect(
    "../../database/aqi_database.db"
)

print("SQLite database connected successfully!")

# =========================
# STORE DATA INTO DATABASE
# =========================

df.to_sql(
    "pollution_data",
    connection,
    if_exists="replace",
    index=False
)

print("Data inserted into SQLite database successfully!")

# =========================
# VERIFY DATABASE
# =========================

query = """
SELECT *
FROM pollution_data
LIMIT 5
"""

result = pd.read_sql(
    query,
    connection
)

print("\nSample Data from Database:\n")

print(result)

# =========================
# CLOSE DATABASE CONNECTION
# =========================

connection.close()

print("\nETL pipeline executed successfully!")

import pandas as pd
import sqlite3

# =========================
# LOAD RAW DATA
# =========================

df = pd.read_csv(
    "../raw/pollution_data.csv"
)

print("Raw dataset loaded successfully!")

# =========================
# HANDLE MISSING VALUES
# =========================

df['pollutant_avg'] = df['pollutant_avg'].fillna(
    df['pollutant_avg'].median()
)

df['pollutant_min'] = df['pollutant_min'].fillna(
    df['pollutant_min'].median()
)

df['pollutant_max'] = df['pollutant_max'].fillna(
    df['pollutant_max'].median()
)

print("Missing values handled successfully!")

# =========================
# REMOVE DUPLICATES
# =========================

df.drop_duplicates(inplace=True)

print("Duplicates removed successfully!")

# =========================
# CONVERT DATETIME COLUMN
# =========================

df['last_update'] = pd.to_datetime(
    df['last_update'],
    dayfirst=True
)

print("Datetime conversion completed!")

# =========================
# CREATE TIME FEATURES
# =========================

df['year'] = df['last_update'].dt.year
df['month'] = df['last_update'].dt.month
df['day'] = df['last_update'].dt.day
df['hour'] = df['last_update'].dt.hour
df['weekday'] = df['last_update'].dt.day_name()

print("Time features created successfully!")

# =========================
# AQI CATEGORY FEATURE
# =========================

def classify_air_quality(value):

    if value <= 50:
        return "Good"

    elif value <= 100:
        return "Moderate"

    elif value <= 200:
        return "Poor"

    elif value <= 300:
        return "Very Poor"

    else:
        return "Hazardous"


df['aqi_category'] = df['pollutant_avg'].apply(
    classify_air_quality
)

print("AQI category feature created!")

# =========================
# HAZARD ALERT FEATURE
# =========================

df['hazard_alert'] = df['pollutant_avg'].apply(
    lambda x: 1 if x > 300 else 0
)

print("Hazard alert feature created!")

# =========================
# HEALTH ADVICE FEATURE
# =========================

def health_advice(category):

    if category == "Good":
        return "Air quality is safe"

    elif category == "Moderate":
        return "Sensitive groups should reduce outdoor activity"

    elif category == "Poor":
        return "Wear mask outdoors"

    elif category == "Very Poor":
        return "Avoid prolonged outdoor exposure"

    else:
        return "Stay indoors and avoid outdoor activity"


df['health_advice'] = df['aqi_category'].apply(
    health_advice
)

print("Health advice feature created!")

# =========================
# SAVE CLEANED DATASET
# =========================

df.to_csv(
    "../processed/cleaned_pollution_data.csv",
    index=False
)

print("Processed dataset saved successfully!")

# =========================
# CREATE SQLITE DATABASE
# =========================

connection = sqlite3.connect(
    "../../database/aqi_database.db"
)

print("SQLite database connected successfully!")

# =========================
# STORE DATA INTO DATABASE
# =========================

df.to_sql(
    "pollution_data",
    connection,
    if_exists="replace",
    index=False
)

print("Data inserted into SQLite database successfully!")

# =========================
# VERIFY DATABASE
# =========================

query = """
SELECT *
FROM pollution_data
LIMIT 5
"""

result = pd.read_sql(
    query,
    connection
)

print("\nSample Data from Database:\n")

print(result)

# =========================
# CLOSE DATABASE CONNECTION
# =========================

connection.close()

print("\nETL pipeline executed successfully!")