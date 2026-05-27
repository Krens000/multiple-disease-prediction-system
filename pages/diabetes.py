import streamlit as st
import joblib
import os
from utils.preprocess import preprocess_input

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, "models", "diabetes_model.pkl")

model = joblib.load(model_path)

def app():
    st.title("Intelligent System for Diabetes Prediction")

    st.subheader("Medical Data")

    col1, col2 = st.columns(2)

    with col1:
        pregnancies = st.number_input("Number of Pregnancies")
        glucose = st.number_input("Glucose Level")
        bp = st.number_input("Blood Pressure")
        skin = st.number_input("Skin Thickness")

    with col2:
        insulin = st.number_input("Insulin Level")
        bmi = st.number_input("BMI")
        dpf = st.number_input("Diabetes Pedigree Function")
        age = st.number_input("Age")

    if st.button("Diabetes Test Result"):
        data = preprocess_input([
            pregnancies, glucose, bp, skin,
            insulin, bmi, dpf, age
        ])
        result = model.predict(data)

        if result[0] == 1:
            st.error("High Risk of Diabetes")
        else:
            st.success("Low Risk of Diabetes")