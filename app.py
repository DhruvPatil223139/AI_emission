import streamlit as st
import pandas as pd
import plotly.express as px
import pydeck as pdk
from streamlit_option_menu import option_menu
from PIL import Image

# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(page_title="AI Emission Advisor", layout="wide")

# =====================================
# LOAD LOGO
# =====================================
logo = Image.open("logo.jpg")

# =====================================
# MODERN CSS
# =====================================
st.markdown("""
<style>

body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

/* Top Navbar */
.navbar {
    background-color: #111;
    padding: 15px;
    border-radius: 12px;
}

/* KPI Cards */
.card {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    color: white;
    box-shadow: 0px 8px 25px rgba(0,0,0,0.6);
}

/* Header */
.big-title {
    font-size: 40px;
    font-weight: bold;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# TOP NAVBAR
# =====================================
col1, col2 = st.columns([1,6])

with col1:
    st.image(logo, width=80)

with col2:
    st.markdown("<h1 style='color:white'>AI Emission Advisor</h1>", unsafe_allow_html=True)

st.markdown("---")

# =====================================
# SIDEBAR MENU
# =====================================
with st.sidebar:
    selected = option_menu(
        "Navigation",
        ["Dashboard", "Prediction", "Analytics", "Global Map"],
        icons=["house", "cpu", "bar-chart", "globe"],
        default_index=0,
    )

# =====================================
# MAP DATA
# =====================================
country_data = {
    "India": {"lat": 20.5937, "lon": 78.9629, "emission": 2.5},
    "USA": {"lat": 37.0902, "lon": -95.7129, "emission": 14.7},
    "China": {"lat": 35.8617, "lon": 104.1954, "emission": 7.6},
    "Germany": {"lat": 51.1657, "lon": 10.4515, "emission": 8.9},
}

df_map = pd.DataFrame(country_data).T.reset_index()
df_map.columns = ["Country", "lat", "lon", "Emission"]

# =====================================
# DASHBOARD
# =====================================
if selected == "Dashboard":

    st.markdown('<p class="big-title">🌱 Global Emission Overview</p>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="card"><h3>CO2 Reduction</h3><h1>72%</h1></div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card"><h3>EV Adoption</h3><h1>38%</h1></div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="card"><h3>Energy Saved</h3><h1>1.2M Tons</h1></div>', unsafe_allow_html=True)

    st.markdown("### 📈 Emission Trend")

    chart_data = pd.DataFrame({
        "Year": [2018, 2019, 2020, 2021, 2022],
        "Emission": [90, 85, 70, 65, 55]
    })

    fig = px.line(chart_data, x="Year", y="Emission", template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

# =====================================
# PREDICTION PAGE
# =====================================
if selected == "Prediction":

    st.title("🤖 AI Emission Prediction")

    col1, col2 = st.columns(2)

    with col1:
        distance = st.slider("Distance Travelled", 10, 500, 120)
        efficiency = st.slider("Battery Efficiency", 1, 10, 6)

    prediction = round(distance * (10 - efficiency) * 0.02, 2)

    st.success(f"🌍 Predicted CO2 Emission: {prediction} kg")

    fig = px.bar(
        x=["EV", "Petrol", "Diesel"],
        y=[prediction, 45, 38],
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)

# =====================================
# ANALYTICS
# =====================================
if selected == "Analytics":

    st.title("📊 Emission Analytics")

    data = pd.DataFrame({
        "Vehicle": ["EV", "Petrol", "Diesel"],
        "Emission": [12, 45, 38]
    })

    fig1 = px.pie(data, names="Vehicle", values="Emission", template="plotly_dark")
    st.plotly_chart(fig1, use_container_width=True)

# =====================================
# GLOBAL MAP
# =====================================
if selected == "Global Map":

    st.title("🌍 Global Emission Map")

    st.pydeck_chart(pdk.Deck(
        map_style="mapbox://styles/mapbox/dark-v9",
        initial_view_state=pdk.ViewState(latitude=20, longitude=0, zoom=1.2),
        layers=[
            pdk.Layer(
                "ScatterplotLayer",
                data=df_map,
                get_position="[lon, lat]",
                get_radius="Emission * 50000",
                get_color="[0, 255, 200, 160]",
            ),
        ],
    ))

# =====================================
# FOOTER
# =====================================
st.markdown("---")
st.caption("⚡ AI Powered Industry-Ready Emission Intelligence Platform")
