from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

# =========================================
# Load trained models
# =========================================

quality_model = joblib.load("models/quality_model.pkl")
quality_scaler = joblib.load("models/quality_scaler.pkl")

energy_model = joblib.load("models/energy_model.pkl")
energy_scaler = joblib.load("models/energy_scaler.pkl")


# =========================================
# Constants
# =========================================

EMISSION_FACTOR = 0.82
ENERGY_THRESHOLD = 2.2


# =========================================
# Helper function
# Align input features with model features
# =========================================

def prepare_features(df, scaler):

    expected_features = list(scaler.feature_names_in_)

    df_aligned = df.reindex(columns=expected_features, fill_value=0)

    return df_aligned


# =========================================
# Root endpoint
# =========================================

@app.get("/")
def home():

    return {"message": "Manufacturing AI System Running"}


# =========================================
# Prediction endpoint
# =========================================

@app.post("/predict")
def predict(data: dict):

    try:

        df = pd.DataFrame([data])

        # =========================================
        # ENERGY PREDICTION
        # =========================================

        X_energy = prepare_features(df, energy_scaler)

        X_energy_scaled = energy_scaler.transform(X_energy)

        energy_pred = energy_model.predict(X_energy_scaled)

        energy_raw = float(energy_pred.flatten()[0])

        # scale to realistic energy values
        energy = energy_raw / 50


        # =========================================
        # QUALITY PREDICTION
        # =========================================

        X_quality = prepare_features(df, quality_scaler)

        X_quality_scaled = quality_scaler.transform(X_quality)

        quality_pred = quality_model.predict(X_quality_scaled)

        hardness = float(quality_pred[0][0])
        friability = float(quality_pred[0][1])
        dissolution = float(quality_pred[0][2])
        uniformity = float(quality_pred[0][3])


        # limit unrealistic values
        hardness = max(0, min(hardness, 100))
        uniformity = max(0, min(uniformity, 100))


        # =========================================
        # CO2 EMISSION CALCULATION
        # =========================================

        co2 = energy * EMISSION_FACTOR


        # =========================================
        # ROOT CAUSE ANALYSIS
        # =========================================

        reasons = []
        recommendations = []

        temperature = data.get("Temperature_C", 0)
        humidity = data.get("Humidity_Percent", 0)
        motor_speed = data.get("Motor_Speed_RPM", 0)
        vibration = data.get("Vibration_mm_s", 0)
        compression = data.get("Compression_Force_kN", 0)
        flow_rate = data.get("Flow_Rate_LPM", 0)


        # Energy anomaly
        if energy > ENERGY_THRESHOLD:

            reasons.append("Energy consumption above optimal threshold")

            recommendations.append("Reduce machine load or optimize process parameters")


        # Machine vibration
        if vibration > 5:

            reasons.append("High machine vibration detected")

            recommendations.append("Inspect equipment for imbalance or wear")


        # Motor overload
        if motor_speed > 1500:

            reasons.append("Motor operating at very high speed")

            recommendations.append("Reduce motor RPM or adjust machine load")


        # Humidity issue
        if humidity > 70:

            reasons.append("High raw material moisture detected")

            recommendations.append("Improve drying process or control humidity")


        # Temperature issue
        if temperature > 110:

            reasons.append("Process temperature exceeds optimal range")

            recommendations.append("Lower heating temperature to reduce energy")


        # Compression force
        if compression > 25:

            reasons.append("Compression force above optimal level")

            recommendations.append("Optimize compression settings")


        # Flow rate
        if flow_rate > 20:

            reasons.append("High flow rate increasing pump energy consumption")

            recommendations.append("Reduce flow rate or optimize pump operation")


        # Determine system status
        if len(reasons) > 0:

            energy_status = "High"

        else:

            energy_status = "Normal"

            reasons.append("Process operating within optimal parameters")

            recommendations.append("System operating normally")


        # =========================================
        # FINAL RESPONSE
        # =========================================

        return {

            "Hardness": hardness,
            "Friability": friability,
            "Dissolution_Rate": dissolution,
            "Content_Uniformity": uniformity,
            "Energy_Consumption_kW": energy,
            "CO2_Emission_kg": co2,
            "Energy_Status": energy_status,
            "Root_Cause": reasons,
            "Recommendation": recommendations

        }


    except Exception as e:

        return {"error": str(e)}