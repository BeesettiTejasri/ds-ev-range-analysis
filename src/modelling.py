
import pandas as pd
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
df = pd.read_csv("data/processed/cleaned_ev_data.csv")
features = [
    "battery_capacity_kWh",
    "efficiency_wh_per_km",
    "top_speed_kmh",
    "acceleration_0_100_s",
    "seats",
    "torque_nm"
]
X = df[features]
y = df["range_km"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )
}
for name, model in models.items():
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = mse ** 0.5
    r2 = r2_score(y_test, predictions)
    print("\n", name)
    print("MAE:", mae)
    print("MSE:", mse)
    print("RMSE:", rmse)
    print("R2 Score:", r2)
os.makedirs("models", exist_ok=True)
joblib.dump(
    models["Random Forest"],
    "models/random_forest_model.pkl"
)
print("\nRandom Forest model saved successfully.")
