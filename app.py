
import streamlit as st
import pandas as pd
import joblib
st.set_page_config(
    page_title="EV Range Prediction",
    layout="wide"
)
st.title("Electric Vehicle Range Prediction")
st.write(
    "This application predicts the driving range of an electric vehicle "
    "using its technical specifications and a trained Machine Learning model."
)
model_path = "models/random_forest_model.pkl"
rf_model = joblib.load(model_path)
st.header("Enter Electric Vehicle Specifications")
col1, col2 = st.columns(2)
with col1:
    battery_capacity = st.number_input(
        "Battery Capacity (kWh)",
        min_value=1.0,
        value=60.0
    )
    efficiency = st.number_input(
        "Efficiency (Wh/km)",
        min_value=1.0,
        value=160.0
    )
    top_speed = st.number_input(
        "Top Speed (km/h)",
        min_value=1,
        value=160
    )
with col2:
    acceleration = st.number_input(
        "Acceleration (0-100 seconds)",
        min_value=0.1,
        value=8.0
    )
    seats = st.number_input(
        "Number of Seats",
        min_value=1,
        value=5
    )
    torque = st.number_input(
        "Torque (Nm)",
        min_value=0.0,
        value=250.0
    )
input_data = pd.DataFrame([{
    "battery_capacity_kWh": battery_capacity,
    "efficiency_wh_per_km": efficiency,
    "top_speed_kmh": top_speed,
    "acceleration_0_100_s": acceleration,
    "seats": seats,
    "torque_nm": torque
}])
if st.button("Predict Driving Range"):

    predicted_range = rf_model.predict(input_data)[0]

    st.success(
        f"Estimated Driving Range: {predicted_range:.2f} km"
    )
df = pd.read_csv("data/EV_Cleaned_2025.csv")
st.header("Compare Electric Vehicles")
ev_models = df["model"].dropna().unique()
selected_evs = st.multiselect(
    "Select two electric vehicles to compare:",
    ev_models
)
if len(selected_evs) > 2:
    st.warning("Please select only two EV models.")
elif len(selected_evs) == 2:
    ev1 = df[df["model"] == selected_evs[0]].iloc[0]
    ev2 = df[df["model"] == selected_evs[1]].iloc[0]
    st.subheader("EV Specification Comparison")
    specifications = [
        "Brand",
        "Battery Capacity (kWh)",
        "Range (km)",
        "Top Speed (km/h)",
        "Efficiency (Wh/km)",
        "Acceleration (seconds)",
        "Seats",
        "Torque (Nm)"
    ]

    values1 = [
        ev1["brand"],
        ev1["battery_capacity_kWh"],
        ev1["range_km"],
        ev1["top_speed_kmh"],
        ev1["efficiency_wh_per_km"],
        ev1["acceleration_0_100_s"],
        ev1["seats"],
        ev1["torque_nm"]
    ]

    values2 = [
        ev2["brand"],
        ev2["battery_capacity_kWh"],
        ev2["range_km"],
        ev2["top_speed_kmh"],
        ev2["efficiency_wh_per_km"],
        ev2["acceleration_0_100_s"],
        ev2["seats"],
        ev2["torque_nm"]
    ]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("**Specification**")
        for item in specifications:
            st.write(str(item))

    with col2:
        st.write(f"**{selected_evs[0]}**")
        for item in values1:
            st.write(str(item))

    with col3:
        st.write(f"**{selected_evs[1]}**")
        for item in values2:
            st.write(str(item))

    st.subheader("Battery Capacity Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            selected_evs[0],
            str(ev1["battery_capacity_kWh"]) + " kWh"
        )

    with col2:
        st.metric(
            selected_evs[1],
            str(ev2["battery_capacity_kWh"]) + " kWh"
        )

    st.subheader("Driving Range Comparison")
    col1, col2 = st.columns(2)
    with col1:
        st.metric(
            selected_evs[0],
            str(ev1["range_km"]) + " km"
        )

    with col2:
        st.metric(
            selected_evs[1],
            str(ev2["range_km"]) + " km"
        )


    st.subheader("EV Efficiency Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            selected_evs[0],
            str(ev1["efficiency_wh_per_km"]) + " Wh/km"
        )

    with col2:
        st.metric(
            selected_evs[1],
            str(ev2["efficiency_wh_per_km"]) + " Wh/km"
        )

    st.subheader("Top Speed Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            selected_evs[0],
            str(ev1["top_speed_kmh"]) + " km/h"
        )

    with col2:
        st.metric(
            selected_evs[1],
            str(ev2["top_speed_kmh"]) + " km/h"
        )

else:

    st.info("Please select two EV models to compare.")