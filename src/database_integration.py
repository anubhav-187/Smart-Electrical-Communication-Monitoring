
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

# Load processed engineering dataset
df = pd.read_csv("data/processed/engineering_analysis.csv")

# Create database directory
DB_DIR = Path("data/processed")
DB_DIR.mkdir(parents=True, exist_ok=True)

# Create SQLite database
engine = create_engine(
    "sqlite:///data/processed/engineering_monitoring.db"
)

# Store data in SQL table
df.to_sql(
    "transformer_monitoring",
    engine,
    if_exists="replace",
    index=False
)

print("Engineering data successfully stored in SQL!")

# Query 1: Total records
with engine.connect() as connection:

    result = connection.execute(
        text("SELECT COUNT(*) FROM transformer_monitoring")
    )

    print("\nTotal records in database:", result.scalar())

    # Query 2: Transformer-wise average temperature
    query = text("""
        SELECT
            transformer_id,
            ROUND(AVG(temperature_c), 2) AS avg_temperature
        FROM transformer_monitoring
        GROUP BY transformer_id
        ORDER BY avg_temperature DESC
    """)

    result = connection.execute(query)

    print("\nTransformer-wise Average Temperature:")

    for row in result:
        print(row)

    # Query 3: Maintenance priority distribution
    query = text("""
        SELECT
            maintenance_priority,
            COUNT(*) AS total_records
        FROM transformer_monitoring
        GROUP BY maintenance_priority
    """)

    result = connection.execute(query)

    print("\nMaintenance Priority Distribution:")

    for row in result:
        print(row)

print("\nSQL database integration completed!")
