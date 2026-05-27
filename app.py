import streamlit as st
from pages import diabetes, heart, parkinson, home

st.set_page_config(layout="wide")

# -------- CSS --------
st.markdown("""
<style>

/* Hide default sidebar */
[data-testid="stSidebar"] {display: none;}

/* Background */
.main {
    background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
    color: white;
}

/* Sidebar */
.sidebar {
    position: fixed;
    width: 260px;
    height: 100vh;
    background: #0b1e2d;
    padding: 20px;
}

/* Buttons */
div.stButton > button {
    width: 100%;
    margin-top: 8px;
    background: #111;
    color: white;
    border-radius: 8px;
    padding: 10px;
}

div.stButton > button:hover {
    background: #ff4b4b;
}

/* Content area */
.content {
    margin-left: 280px;
    padding: 40px;
    max-width: 1000px;
}

/* Card */
.card {
    background: #2f4f5f;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
}

/* Footer */
.footer {
    position: fixed;
    bottom: 10px;
    right: 20px;
    background: #00c9a7;
    padding: 8px 15px;
    border-radius: 10px;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# -------- STATE --------
if "page" not in st.session_state:
    st.session_state.page = "Home"

def set_page(p):
    st.session_state.page = p

# -------- SIDEBAR --------
st.markdown('<div class="sidebar">', unsafe_allow_html=True)

st.markdown("### Multiple Disease Prediction")

st.button("🏠 Home", on_click=set_page, args=("Home",))
st.button("🩺 Diabetes Prediction", on_click=set_page, args=("Diabetes",))
st.button("❤️ Heart Disease Prediction", on_click=set_page, args=("Heart",))
st.button("🧠 Parkinson's Prediction", on_click=set_page, args=("Parkinson",))
st.button("ℹ️ About Us", on_click=set_page, args=("About",))

st.markdown("</div>", unsafe_allow_html=True)

# -------- CONTENT --------
st.markdown('<div class="content">', unsafe_allow_html=True)

page = st.session_state.page

if page == "Home":
    home.app()
elif page == "Diabetes":
    diabetes.app()
elif page == "Heart":
    heart.app()
elif page == "Parkinson":
    parkinson.app()
elif page == "About":
    home.about()

st.markdown("</div>", unsafe_allow_html=True)

# -------- FOOTER --------
st.markdown(
    '<div class="footer">Developed by ❤️ Krens Limbasiya & Vatsal Suliya</div>',
    unsafe_allow_html=True
)