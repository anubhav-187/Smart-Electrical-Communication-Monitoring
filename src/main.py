
import pandas as pd
import numpy as np
from pathlib import Path

# 1. Reproducible simulated data
np.random.seed(42)

# 2. Create data directory
DATA_DIR = Path("data/raw")
DATA_DIR.mkdir(parents=True, exist_ok=True)

# 3. Define transformers
transformers = [
    "TR_001",
    "TR_002",
    "TR_003",
    "TR_004",
    "TR_005"
]

# 4. Generate 30 days of readings
dates = pd.date_range(
    start="2026-01-01",
    periods=30,
    freq="D"
)

records = []

for transformer in transformers:
    for date in dates:

        voltage = np.random.normal(415, 8)
        current = np.random.normal(120, 15)
        temperature = np.random.normal(65, 7)
        load = np.random.uniform(40, 100)

        network_latency = np.random.normal(30, 8)
        packet_loss = np.random.uniform(0, 3)
        uptime = np.random.uniform(95, 100)

        records.append({
            "transformer_id": transformer,
            "date": date,
            "voltage_v": round(voltage, 2),
            "current_a": round(current, 2),
            "temperature_c": round(temperature, 2),
            "load_percent": round(load, 2),
            "network_latency_ms": round(network_latency, 2),
            "packet_loss_percent": round(packet_loss, 2),
            "network_uptime_percent": round(uptime, 2)
        })

# 5. Convert records into DataFrame
df = pd.DataFrame(records)

# 6. Save CSV file
file_path = DATA_DIR / "engineering_data.csv"
df.to_csv(file_path, index=False)

# 7. Display results
print("Dataset generated successfully!")
print("Total records:", len(df))
print("\nFirst 5 records:")
print(df.head())

print("\nDataset saved at:", file_path)
