
import pandas as pd
import os
raw_path = "data/raw/ev_data.csv"
cleaned_path = "data/processed/cleaned_ev_data.csv"
df = pd.read_csv(raw_path)
print("Original dataset shape:", df.shape)
print("\nMissing values before cleaning:")
print(df.isnull().sum())
numeric_columns = [
    "top_speed_kmh",
    "battery_capacity_kWh",
    "number_of_cells",
    "torque_nm",
    "efficiency_wh_per_km",
    "range_km",
    "acceleration_0_100_s",
    "fast_charging_power_kw_dc",
    "towing_capacity_kg",
    "seats",
    "length_mm",
    "width_mm",
    "height_mm"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")
df = df.drop_duplicates()
for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())
categorical_columns = df.select_dtypes(include=["object"]).columns
for column in categorical_columns:
    if df[column].isnull().sum() > 0:
        df[column] = df[column].fillna(
            df[column].mode()[0]
        )
os.makedirs("data/processed", exist_ok=True)
df.to_csv(cleaned_path, index=False)
print("\nMissing values after cleaning:")
print(df.isnull().sum())
print("\nCleaned dataset shape:", df.shape)
print("Cleaned dataset saved successfully.")
