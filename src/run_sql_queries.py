
import sqlite3
import pandas as pd
from pathlib import Path

# Database connection
db_path = Path("data/processed/engineering_monitoring.db")
connection = sqlite3.connect(db_path)

# Read SQL file
sql_file = Path("sql/combined_engineering_analysis.sql")
query = sql_file.read_text(encoding="utf-8").strip()

print("Executing SQL query...")

# Execute query
result = pd.read_sql_query(query, connection)

print("\n===== COMBINED ENGINEERING ANALYSIS =====")
print(result.to_string(index=False))

connection.close()

print("\nSQL query executed successfully!")
