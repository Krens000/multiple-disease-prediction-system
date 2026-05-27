import streamlit as st
import joblib
import os
from utils.preprocess import preprocess_input

# -------- PATH SETUP --------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, "models", "heart_model.pkl")

model = joblib.load(model_path)


# -------- PAGE FUNCTION --------
def app():
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("## ❤️ Intelligent System for Heart Disease Prediction")

    st.markdown("### Medical Data")

    col1, col2 = st.columns(2)

    # -------- COLUMN 1 --------
    with col1:
        age = st.number_input("Age", min_value=0)
        sex = st.number_input("Sex (0 = Female, 1 = Male)", min_value=0, max_value=1)
        cp = st.number_input("Chest Pain Type (0–3)", min_value=0, max_value=3)
        trestbps = st.number_input("Resting Blood Pressure")
        chol = st.number_input("Cholesterol")
        fbs = st.number_input("Fasting Blood Sugar (0 = No, 1 = Yes)", min_value=0, max_value=1)

    # -------- COLUMN 2 --------
    with col2:
        restecg = st.number_input("Rest ECG (0–2)", min_value=0, max_value=2)
        thalach = st.number_input("Max Heart Rate")
        exang = st.number_input("Exercise Induced Angina (0 = No, 1 = Yes)", min_value=0, max_value=1)
        oldpeak = st.number_input("ST Depression (oldpeak)", format="%.2f")
        slope = st.number_input("Slope (0–2)", min_value=0, max_value=2)
        ca = st.number_input("Number of Major Vessels (0–3)", min_value=0, max_value=3)

    thal = st.number_input("Thalassemia (0–3)", min_value=0, max_value=3)

    # -------- PREDICTION --------
    if st.button("Heart Disease Test Result"):

        feature_values = [
            age, sex, cp, trestbps, chol, fbs,
            restecg, thalach, exang,
            oldpeak, slope, ca, thal
        ]

        data = preprocess_input(feature_values)

        result = model.predict(data)

        if result[0] == 1:
            st.error("⚠️ High Risk of Heart Disease")
        else:
            st.success("✅ Low Risk of Heart Disease")

    st.markdown('</div>', unsafe_allow_html=True)