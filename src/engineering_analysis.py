
import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/engineering_data.csv")

# Convert date into datetime format
df["date"] = pd.to_datetime(df["date"])

# Illustrative monitoring thresholds
# These are project assumptions, not certified equipment limits.

df["voltage_alert"] = (
    (df["voltage_v"] < 400) |
    (df["voltage_v"] > 430)
)

df["temperature_alert"] = df["temperature_c"] > 80

df["load_alert"] = df["load_percent"] > 90

df["latency_alert"] = df["network_latency_ms"] > 50

df["packet_loss_alert"] = df["packet_loss_percent"] > 2

df["uptime_alert"] = df["network_uptime_percent"] < 96

# Calculate total number of abnormal indicators
alert_columns = [
    "voltage_alert",
    "temperature_alert",
    "load_alert",
    "latency_alert",
    "packet_loss_alert",
    "uptime_alert"
]

df["risk_score"] = df[alert_columns].sum(axis=1)

# Assign monitoring priority
df["maintenance_priority"] = df["risk_score"].apply(
    lambda score: (
        "HIGH" if score >= 3
        else "MEDIUM" if score >= 1
        else "NORMAL"
    )
)

# Display analysis
print("===== ENGINEERING MONITORING REPORT =====")

print("\nPriority Distribution:")
print(df["maintenance_priority"].value_counts())

print("\nAlert Counts:")
print(df[alert_columns].sum())

print("\nHigh Priority Observations:")
high_risk = df[df["maintenance_priority"] == "HIGH"]

print(high_risk[
    ["transformer_id", "date", "temperature_c",
     "load_percent", "network_latency_ms", "risk_score"]
])

from pathlib import Path

output_path = Path("data/processed")
output_path.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path / "engineering_analysis.csv", index=False)

print("\nAnalysis saved successfully!")
print("\nAnalysis saved successfully:", output_path)
