
import streamlit as st
from weather import get_weather
from model import recommend_crop

st.set_page_config(page_title="Precision Farming System", page_icon="🌱", layout="wide")

st.markdown("""
<style>
.big-title {font-size:40px; font-weight:700; color:#2E7D32;}
.card {background:#F1F8E9; padding:20px; border-radius:12px;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="big-title">🌱 Precision Farming Analysis Dashboard</div>', unsafe_allow_html=True)
st.write("Smart agriculture using **Live Weather + Machine Learning**")
st.divider()

col1, col2 = st.columns([1,2])

with col1:
    st.markdown("### 🌾 Soil Parameters")
    N = st.slider("Nitrogen (N)", 0, 140, 60)
    P = st.slider("Phosphorus (P)", 0, 140, 40)
    K = st.slider("Potassium (K)", 0, 140, 40)
    ph = st.slider("Soil pH", 3.5, 9.0, 6.5)
    city = st.text_input("City", "Kolkata")

with col2:
    st.markdown("### ☁️ Live Weather")
    if st.button("Fetch Live Weather"):
        weather = get_weather(city)
        if weather:
            st.success("Weather fetched successfully")
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("🌡 Temp (°C)", weather["temperature"])
            c2.metric("💧 Humidity (%)", weather["humidity"])
            c3.metric("🌧 Rainfall (mm)", weather["rainfall"])
            c4.metric("☁ Condition", weather["condition"])

            if st.button("🌾 Analyze Crop"):
                data = [N, P, K, weather["temperature"], weather["humidity"], ph, weather["rainfall"]]
                crop = recommend_crop(data)
                st.markdown(f"<div class='card'><h2>Recommended Crop</h2><h1>{crop}</h1></div>", unsafe_allow_html=True)
        else:
            st.error("Weather data not available")
