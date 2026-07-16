import streamlit as st
from services.weather_service import get_weather
import joblib
import os
import pandas as pd
from datetime import datetime

@st.cache_resource
def load_model():
    model_path = os.path.join("models", "energy_prediction_model.pkl")
    return joblib.load(model_path)


# Page Configuration

st.set_page_config(
    page_title="WattWise AI",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Session State

if "analysis_started" not in st.session_state:
    st.session_state.analysis_started = False


# Custom CSS

st.markdown("""
<style>

.main{
    background-color:#F8FAFC;
}

[data-testid="stSidebar"]{
    display:none;
}

[data-testid="collapsedControl"]{
    display:none;
}

.title{
    font-size:55px;
    font-weight:700;
    color:#003366;
}

.tagline{
    font-size:28px;
    color:#475569;
}

.desc{
    font-size:18px;
    color:#64748B;
    line-height:1.8;
}

</style>
""", unsafe_allow_html=True)

# HOME

left, right = st.columns([2,1])

with left:

    st.markdown("<div class='title'> WattWise AI</div>", unsafe_allow_html=True)

    st.markdown(
        "<div class='tagline'>Smart Home Energy Consumption Predictor</div>",
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown("""
<div class='desc'>

Predict your home's electricity consumption using
live weather conditions, household activity,
and machine learning.

</div>
""", unsafe_allow_html=True)

    st.write("")

    if not st.session_state.analysis_started:

        if st.button("🚀 Start Analysis", use_container_width=True):

            st.session_state.analysis_started = True
            st.rerun()

with right:

    st.image("asset/assetslogo.png", width=300)

st.write("")
st.write("")

st.subheader("What WattWise AI Offers")

c1, c2, c3 = st.columns(3)

with c1:
    st.info("⚡ Energy Prediction")

with c2:
    st.info("🌦 Live Weather")

with c3:
    st.info("💡 Smart Recommendations")

# ANALYSIS SECTION

if st.session_state.analysis_started:

    st.divider()

    st.header("Home Energy Analysis")

    city = st.text_input(
        "Enter your City",
        placeholder="Example: Prayagraj"
    )

    activity_level = st.selectbox(
    "🏠 Current Household Activity",
    [
        "🟢 Low (Few appliances running)",
        "🟡 Moderate (Normal daily usage)",
        "🔴 High (Many appliances running)"
    ]
)

    activity_map = {
        "🟢 Low (Few appliances running)": 0,
        "🟡 Moderate (Normal daily usage)": 10,
        "🔴 High (Many appliances running)": 20
}

    lights = activity_map[activity_level]

    tariff = st.slider(
    "⚡ Select Electricity Tariff (₹ / kWh)",
    min_value=7,
    max_value=15,
    value=8,
    step=1,
    help="Choose your state's approximate electricity tariff."
)

    if st.button("⚡ Predict Energy Consumption", use_container_width=True):

        if city.strip() == "":
            st.error("Please enter your city.")
        else:

            with st.spinner("Fetching live weather..."):

                weather = get_weather(city)


            if weather is None:

                st.error("Unable to fetch weather for this city.")

            else:

                st.success("Live Weather Retrieved Successfully")
                # ============================
                # Live Weather Summary
                # ============================

                col1, col2, col3, col4 = st.columns(4)

                with col1:
                    st.metric(
                        "🌡 Temperature",
                        f"{weather['temperature']:.1f} °C"
                    )

                with col2:
                    st.metric(
                        "💧 Humidity",
                        f"{weather['humidity']} %"
                    )

                with col3:
                    st.metric(
                        "🌬 Wind",
                        f"{weather['windspeed']:.1f} km/h"
                    )

                with col4:
                    st.metric(
                        "🧭 Pressure",
                        f"{weather['pressure']:.1f} hPa"
                    )

                st.divider()
                try:
                    model = load_model()

# Current Date & Time
                    now = datetime.now()

                    hour = now.hour
                    day = now.day
                    month = now.month

# Create input dataframe
                    input_data = pd.DataFrame({
                        "lights": [lights],
                        "T_out": [weather["temperature"]],
                        "RH_out": [weather["humidity"]],
                        "Press_mm_hg": [weather["pressure"]],
                        "Windspeed": [weather["windspeed"]],
                        "hour": [hour],
                        "day": [day],
                        "month": [month]
                    })


# Predict
                    
                    prediction = model.predict(input_data)[0]

                    st.divider()

 # Energy Consumption Card
                   
                    st.subheader("⚡ Energy Analysis Report")

                    if prediction < 50:
                        level = "🟢 LOW"
                        message = "Your home is currently consuming a low amount of energy."

                    elif prediction < 100:
                        level = "🟡 MODERATE"
                        message = "Your energy usage is within the normal range."

                    else:
                        level = "🔴 HIGH"
                        message = "High energy consumption detected."

                    c1, c2 = st.columns([2, 1])

                    with c1:
                        st.metric(
                            "⚡ Predicted Energy Consumption",
                            f"{prediction:.2f} Wh"
                        )

                    with c2:
                        st.metric(
                            "Consumption Level",
                            level
                        )

                    st.info(message)

                    st.divider()

                    
# Electricity Cost Estimation

                    st.subheader("💰 Electricity Cost Estimator")

                    # Current prediction (Wh for 10 minutes)
                    current_energy = prediction

                    # Convert to kWh
                    current_kwh = current_energy / 1000

                    # Estimated daily consumption
                    daily_kwh = current_kwh * 144

                    # Estimated daily cost
                    daily_cost = daily_kwh * tariff

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric(
                            "⚡ Current Energy",
                            f"{current_energy:.2f} Wh"
                        )

                    with col2:
                        st.metric(
                            "📅 Daily Estimate",
                            f"{daily_kwh:.2f} kWh"
                        )

                    with col3:
                        st.metric(
                            "💰 Daily Cost",
                            f"₹ {daily_cost:.2f}"
                        )

                    st.info(
                        "These values are estimated from the current weather conditions and appliance usage."
                    )

                    st.divider()

        
                    # ============================
                    # AI Smart Recommendations
                    # ============================

                    st.subheader("🤖 AI Smart Recommendations")

                    recommendations = []

                    # Energy
                    if prediction < 50:
                        recommendations.append("✅ Energy consumption is low. Keep maintaining efficient usage.")
                    elif prediction < 100:
                        recommendations.append("💡 Moderate energy usage. Turning off unused appliances can reduce consumption.")
                    else:
                        recommendations.append("⚡ High energy usage detected. Reduce unnecessary appliance usage.")

                    # Temperature
                    if weather["temperature"] >= 32:
                        recommendations.append("🌡 Outdoor temperature is high. Prefer natural ventilation before using AC.")
                    else:
                        recommendations.append("🌤 Weather is comfortable. Make use of fresh air whenever possible.")

                    # Household Activity
                    if activity_level == "🔴 High (Many appliances running)":
                        recommendations.append(
                            "⚡ High household activity detected. Turning off unused appliances can significantly reduce electricity usage."
                        )

                    elif activity_level == "🟡 Moderate (Normal daily usage)":
                        recommendations.append(
                            "💡 Household activity is normal. Small energy-saving habits can further reduce consumption."
                        )

                    else:
                        recommendations.append(
                            "✅ Your household activity is already energy efficient."
                        )

                    
                    # Cost
                    if daily_cost >= 80:
                        recommendations.append("💰 Your estimated daily electricity cost is high. Reducing usage can lower your bill.")
                    else:
                        recommendations.append("💰 Your estimated electricity cost is within a reasonable range.")

                    # Display
                    for tip in recommendations:
                        st.write(f"✓ {tip}")

                    st.divider()
   
                except Exception as e:
                    st.error(f"❌ Model Loading Failed: {e}")

                col1, col2, col3 = st.columns([1, 2, 1])

                with col2:
                    if st.button("🏠 Analyze Another Home", use_container_width=True):
                        st.session_state.analysis_started = False
                        st.rerun()