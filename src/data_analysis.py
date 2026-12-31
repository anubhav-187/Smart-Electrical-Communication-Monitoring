
import pandas as pd

# Load engineering dataset
df = pd.read_csv("data/raw/engineering_data.csv")

print("===== DATASET OVERVIEW =====")
print("Shape:", df.shape)

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE RECORDS =====")
print(df.duplicated().sum())

print("\n===== STATISTICAL SUMMARY =====")
print(df.describe().round(2))

print("\n===== TRANSFORMER COUNT =====")
print(df["transformer_id"].value_counts())
