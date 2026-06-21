import sqlite3
import pandas as pd

conn = sqlite3.connect("food_waste.db")

tables = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table'",
    conn
)

print(tables)

conn.close()