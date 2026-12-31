
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load processed engineering data
df = pd.read_csv("data/processed/engineering_analysis.csv")

# Create dashboard output folder
OUTPUT_DIR = Path("dashboard")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Calculate transformer-wise averages
summary = df.groupby("transformer_id")[
    ["temperature_c", "load_percent", "voltage_v"]
].mean()

# GRAPH 1: Average temperature by transformer
plt.figure(figsize=(9, 5))
summary["temperature_c"].plot(kind="bar")
plt.title("Average Transformer Temperature")
plt.xlabel("Transformer ID")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "average_temperature.png")
plt.show()

# GRAPH 2: Average load by transformer
plt.figure(figsize=(9, 5))
summary["load_percent"].plot(kind="bar")
plt.title("Average Transformer Load")
plt.xlabel("Transformer ID")
plt.ylabel("Load (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "average_load.png")
plt.show()

# GRAPH 3: Maintenance priority distribution
plt.figure(figsize=(7, 5))
df["maintenance_priority"].value_counts().reindex(
    ["HIGH", "MEDIUM", "NORMAL"]
).plot(kind="bar")
plt.title("Maintenance Priority Distribution")
plt.xlabel("Priority")
plt.ylabel("Number of Observations")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "maintenance_priority.png")
plt.show()

print("All engineering graphs generated successfully!")
print("Graphs saved inside dashboard folder.")
