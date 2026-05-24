import sqlite3

print("SQLite working!")

# =========================
# CONNECT DATABASE
# =========================

connection = sqlite3.connect(
    "database/aqi_database.db"
)

print("Database connected successfully!")

# =========================
# CREATE CURSOR
# =========================

cursor = connection.cursor()

# =========================
# TEST QUERY
# =========================

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
)

tables = cursor.fetchall()

print("\nTables in Database:\n")

print(tables)

# =========================
# CLOSE CONNECTION
# =========================

connection.close()

print("\nConnection closed successfully!")