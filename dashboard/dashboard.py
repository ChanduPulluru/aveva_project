import streamlit as st
import requests

st.title("AI-Driven Manufacturing Intelligence")

st.subheader("Batch Parameter Input")

temperature = st.slider("Temperature (°C)", 50, 150, 90)
humidity = st.slider("Humidity (%)", 10, 100, 40)
motor_speed = st.slider("Motor Speed (RPM)", 500, 2000, 1200)
vibration = st.slider("Machine Vibration (mm/s)", 0, 10, 3)
pressure = st.slider("Pressure (Bar)", 0, 5, 1)
flow_rate = st.slider("Flow Rate (LPM)", 1, 30, 10)
compression = st.slider("Compression Force (kN)", 5, 40, 20)
time = st.slider("Process Time (Minutes)", 1, 30, 10)


if st.button("Predict Batch Performance"):

    data = {
        "Temperature_C": temperature,
        "Humidity_Percent": humidity,
        "Motor_Speed_RPM": motor_speed,
        "Vibration_mm_s": vibration,
        "Pressure_Bar": pressure,
        "Flow_Rate_LPM": flow_rate,
        "Compression_Force_kN": compression,
        "Time_Minutes": time
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=data
    )

    result = response.json()

    st.subheader("Prediction Results")

    st.metric("Hardness", round(result["Hardness"],2))
    st.metric("Friability", round(result["Friability"],2))
    st.metric("Dissolution Rate", round(result["Dissolution_Rate"],2))
    st.metric("Content Uniformity", round(result["Content_Uniformity"],2))

    st.subheader("Energy Analysis")

    st.metric("Energy Consumption (kW)", round(result["Energy_Consumption_kW"],2))
    st.metric("CO2 Emission (kg)", round(result["CO2_Emission_kg"],2))

    st.subheader("System Status")

    st.write(result["Energy_Status"])

    st.subheader("Root Cause Analysis")

    for r in result["Root_Cause"]:
        st.write("•", r)

    st.subheader("Recommendations")

    for r in result["Recommendation"]:
        st.write("•", r)