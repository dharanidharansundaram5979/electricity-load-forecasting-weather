import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Electricity Load Forecasting", page_icon="⚡", layout="wide")

st.title("⚡ Electricity Load Forecasting with Weather Data")
st.write("Predict next-hour electricity demand using weather, time and recent load information.")

model = joblib.load("best_model.pkl")
features = joblib.load("features.pkl")

st.subheader("Enter prediction inputs")

c1, c2, c3 = st.columns(3)

with c1:
    temp = st.number_input("Temperature (°C)", value=30.0)
    dwpt = st.number_input("Dew point (°C)", value=20.0)
    rhum = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=60.0)
    wdir = st.number_input("Wind direction (°)", min_value=0.0, max_value=360.0, value=180.0)

with c2:
    wspd = st.number_input("Wind speed (m/s)", min_value=0.0, value=2.0)
    pres = st.number_input("Pressure (hPa)", value=1010.0)
    hour = st.slider("Hour", 0, 23, 12)
    day_of_week = st.slider("Day of week (Mon=0)", 0, 6, 0)

with c3:
    day = st.slider("Day of month", 1, 31, 15)
    month = st.slider("Month", 1, 12, 6)
    is_weekend = st.selectbox("Weekend?", [0, 1])
    lag_1 = st.number_input("Previous-hour demand (kW)", value=5000.0)
    lag_24 = st.number_input("Demand 24 hours earlier (kW)", value=5000.0)
    rolling_mean_24 = st.number_input("Past 24-hour average demand (kW)", value=5000.0)
    rolling_std_24 = st.number_input("Past 24-hour demand std", value=500.0)

if st.button("⚡ Predict Next-Hour Load", use_container_width=True):
    X = pd.DataFrame([{
        "temp": temp,
        "dwpt": dwpt,
        "rhum": rhum,
        "wdir": wdir,
        "wspd": wspd,
        "pres": pres,
        "hour": hour,
        "day_of_week": day_of_week,
        "day": day,
        "month": month,
        "is_weekend": is_weekend,
        "lag_1": lag_1,
        "lag_24": lag_24,
        "rolling_mean_24": rolling_mean_24,
        "rolling_std_24": rolling_std_24
    }])[features]

    prediction = model.predict(X)[0]
    st.success(f"Predicted next-hour electricity demand: {prediction:,.2f} kW")
    st.caption("Demo version: weather and recent-demand values are entered manually.")
