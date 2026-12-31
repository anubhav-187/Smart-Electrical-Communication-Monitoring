
import joblib
import pandas as pd
from pathlib import Path

# Load saved ML model
model_path = Path("models/maintenance_risk_model.pkl")

model = joblib.load(model_path)

# New transformer monitoring data
new_data = pd.DataFrame({
    "voltage_v": [415.0, 425.0, 405.0],
    "current_a": [120.0, 145.0, 110.0],
    "temperature_c": [65.0, 78.0, 55.0],
    "load_percent": [65.0, 95.0, 50.0],
    "network_latency_ms": [25.0, 55.0, 20.0],
    "packet_loss_percent": [0.5, 2.5, 0.3],
    "network_uptime_percent": [99.0, 95.5, 99.5]
})

# Predict maintenance priority
predictions = model.predict(new_data)

# Add predictions to input data
new_data["predicted_priority"] = predictions

print("\n===== TRANSFORMER MAINTENANCE PREDICTION =====")
print(new_data.to_string(index=False))

# Save prediction results
output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "maintenance_predictions.csv"

new_data.to_csv(output_file, index=False)

print("\nPredictions saved successfully!")
print(f"File location: {output_file}")
