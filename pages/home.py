import streamlit as st

def app():
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("## 🚀 Welcome to Multiple Disease Prediction App")

    st.markdown("""
    ### AI-Based Health Prediction System

    This application helps predict:

    - 🩺 Diabetes  
    - ❤️ Heart Disease  
    - 🧠 Parkinson’s Disease  

    ### Why This Matters
    Early detection can significantly improve treatment outcomes and reduce health risks.

    ### Key Features
    - ⚡ Instant predictions  
    - 🧠 Machine Learning models  
    - 💻 Simple and clean interface  
    """)

    st.markdown('</div>', unsafe_allow_html=True)


def about():
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("## ℹ️ About This Project")

    st.markdown("""
    This AI-powered application predicts multiple diseases using trained machine learning models.

    It allows users to input medical parameters and receive real-time predictions.

    ### Technologies Used
    - Python  
    - Streamlit  
    - Scikit-learn  

    ### Objective
    To provide accessible and fast health risk assessments using AI.

    ### Developers
    **Krens Limbasiya & Vatsal Suliya**
    """)

    st.markdown('</div>', unsafe_allow_html=True)