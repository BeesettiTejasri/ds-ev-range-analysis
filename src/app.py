
import streamlit as st
import pandas as pd
import joblib
model = joblib.load("models/random_forest_model.pkl")
df = pd.read_csv("data/processed/cleaned_ev_data.csv")
st.title("Electric Vehicle Range Prediction")
st.write("Predict EV driving range and compare electric vehicles.")
features = [
    "battery_capacity_kWh",
    "efficiency_wh_per_km",
    "top_speed_kmh",
    "acceleration_0_100_s",
    "seats",
    "torque_nm"
]
st.header("EV Range Calculator")
battery = st.number_input(
    "Battery Capacity (kWh)", min_value=1.0, value=50.0
)
efficiency = st.number_input(
    "Efficiency (Wh/km)", min_value=1.0, value=160.0
)
speed = st.number_input(
    "Top Speed (km/h)", min_value=1.0, value=150.0
)
acceleration = st.number_input(
    "Acceleration 0-100 (seconds)", min_value=0.1, value=8.0
)
seats = st.number_input(
    "Number of Seats", min_value=1, value=5
)
torque = st.number_input(
    "Torque (Nm)", min_value=0.0, value=300.0
)
if st.button("Predict Range"):
    input_data = pd.DataFrame(
        [[battery, efficiency, speed, acceleration, seats, torque]],
        columns=features
    )
    prediction = model.predict(input_data)
    st.success(
        "Estimated EV Range: {:.2f} km".format(prediction[0])
    )
st.header("Compare Two Electric Vehicles")
df["vehicle_label"] = (
    df["brand"].astype(str) + " " +
    df["model"].astype(str) + " (Row " +
    df.index.astype(str) + ")"
)
vehicle_options = df["vehicle_label"].tolist()
vehicle1 = st.selectbox(
    "Select First EV", vehicle_options, index=0
)
vehicle2 = st.selectbox(
    "Select Second EV", vehicle_options,
    index=1 if len(vehicle_options) > 1 else 0
)
if st.button("Compare EVs"):
    if vehicle1 == vehicle2:
        st.warning("Please select two different vehicles.")
    else:
        ev1 = df[df["vehicle_label"] == vehicle1].iloc[0]
        ev2 = df[df["vehicle_label"] == vehicle2].iloc[0]
        comparison_columns = [
            "brand",
            "model",
            "battery_capacity_kWh",
            "range_km",
            "efficiency_wh_per_km",
            "top_speed_kmh",
            "acceleration_0_100_s",
            "seats"
        ]
        comparison = pd.DataFrame({
            "First EV": ev1[comparison_columns],
            "Second EV": ev2[comparison_columns]
        })
        st.subheader("EV Specification Comparison")
        st.write(comparison)
