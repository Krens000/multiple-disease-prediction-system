import streamlit as st
import joblib
import os
from utils.preprocess import preprocess_input

# -------- PATH SETUP --------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, "models", "parkinson_model.pkl")

model = joblib.load(model_path)


# -------- PAGE FUNCTION --------
def app():
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("## 🧠 Intelligent System for Parkinson’s Prediction")

    st.markdown("### Vocal Measurements")

    col1, col2 = st.columns(2)

    # -------- COLUMN 1 --------
    with col1:
        fo = st.number_input("Average Vocal Frequency (MDVP:Fo)", format="%.6f")
        fhi = st.number_input("Maximum Vocal Frequency (MDVP:Fhi)", format="%.6f")
        flo = st.number_input("Minimum Vocal Frequency (MDVP:Flo)", format="%.6f")
        jitter = st.number_input("Jitter (%)", format="%.6f")
        jitter_abs = st.number_input("Jitter (Abs)", format="%.6f")
        rap = st.number_input("RAP", format="%.6f")
        ppq = st.number_input("PPQ", format="%.6f")
        ddp = st.number_input("DDP", format="%.6f")
        shimmer = st.number_input("Shimmer", format="%.6f")
        shimmer_db = st.number_input("Shimmer (dB)", format="%.6f")
        apq3 = st.number_input("APQ3", format="%.6f")

    # -------- COLUMN 2 --------
    with col2:
        apq5 = st.number_input("APQ5", format="%.6f")
        apq = st.number_input("APQ", format="%.6f")
        dda = st.number_input("DDA", format="%.6f")
        nhr = st.number_input("Noise-to-Harmonics Ratio (NHR)", format="%.6f")
        hnr = st.number_input("Harmonics-to-Noise Ratio (HNR)", format="%.6f")
        rpde = st.number_input("RPDE", format="%.6f")
        dfa = st.number_input("DFA", format="%.6f")
        spread1 = st.number_input("Spread1", format="%.6f")
        spread2 = st.number_input("Spread2", format="%.6f")
        d2 = st.number_input("D2", format="%.6f")
        ppe = st.number_input("PPE", format="%.6f")

    # -------- PREDICTION --------
    if st.button("Parkinson's Test Result"):

        feature_values = [
            fo, fhi, flo, jitter, jitter_abs,
            rap, ppq, ddp, shimmer, shimmer_db,
            apq3, apq5, apq, dda, nhr,
            hnr, rpde, dfa, spread1,
            spread2, d2, ppe
        ]

        data = preprocess_input(feature_values)

        result = model.predict(data)

        if result[0] == 1:
            st.error("⚠️ High Risk of Parkinson’s Disease")
        else:
            st.success("✅ Low Risk of Parkinson’s Disease")

    st.markdown('</div>', unsafe_allow_html=True)