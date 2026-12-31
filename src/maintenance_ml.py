
import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load dataset
file_path = Path("data/processed/engineering_analysis.csv")
df = pd.read_csv(file_path)

# Input features
features = [
    "voltage_v",
    "current_a",
    "temperature_c",
    "load_percent",
    "network_latency_ms",
    "packet_loss_percent",
    "network_uptime_percent"
]

X = df[features]
y = df["maintenance_priority"]

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

# Train model
model.fit(X_train, y_train)

print("\nModel training completed!")

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("\n===== MODEL EVALUATION =====")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        labels=["HIGH", "MEDIUM", "NORMAL"],
        zero_division=0
    )
)

print("\nConfusion Matrix:")
print(
    confusion_matrix(
        y_test,
        y_pred,
        labels=["HIGH", "MEDIUM", "NORMAL"]
    )
)

# Feature importance
importance = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\n===== FEATURE IMPORTANCE =====")
print(importance.to_string(index=False))
# Save trained model
model_dir = Path("models")
model_dir.mkdir(parents=True, exist_ok=True)

joblib.dump(
    model,
    model_dir / "maintenance_risk_model.pkl"
)

print("\nML model saved successfully!")
print("Location: models/maintenance_risk_model.pkl")
