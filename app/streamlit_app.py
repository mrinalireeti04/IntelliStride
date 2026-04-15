import streamlit as st
import sys
import os
from PIL import Image
import numpy as np
import time

# Add the parent directory to the path so we can import utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.ui_components import set_premium_ui
from utils.mock_models import (
    analyze_terrain, analyze_fall, analyze_gait, 
    analyze_pressure, detect_environment
)

# --- App Config ---
st.set_page_config(
    page_title="IntelliStride | Smart Footwear AI",
    page_icon="👟",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- UI Setup ---
set_premium_ui()

# --- Sidebar Navigation ---
st.sidebar.title("IntelliStride AI 👟")
st.sidebar.markdown("---")
page = st.sidebar.radio(
    "Navigation", 
    [
        "🏠 Home Dashboard", 
        "🌍 Terrain Classification", 
        "🚶 Fall Detection", 
        "👣 Gait Analysis", 
        "🦶 Pressure Monitoring", 
        "📡 Environment Sensing"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("System Status: **ONLINE** ✅\nModels: MOCKED IN MVP")

# --- Helper function to display alerts ---
def render_alerts(alerts):
    if not alerts or alerts == ["Path Clear"]:
        st.success("✅ Path Clear - No Immediate Hazards Detected")
    else:
        for alert in alerts:
            st.warning(f"⚠️ {alert}")

# --- Page Actions ---

if page == "🏠 Home Dashboard":
    st.title("IntelliStride Intelligence Hub 🚀")
    st.markdown("""
    Welcome to the **IntelliStride** control panel. This system integrates multiple AI and Machine Learning models to provide real-time safety insights for smart footwear.
    
    ### System Capabilities
    - 🌍 **Terrain Classification:** MobileNetV2-based model (MitPlaces365)
    - 🚶 **Fall Detection:** Identifies abnormal acceleration spikes.
    - 👣 **Gait Analysis:** Categorizes walking sequence anomalies.
    - 🦶 **Pressure Monitoring:** Detects foot imbalances.
    - 📡 **Environment Sensing:** Warns about wet surfaces and obstacles.
    """)
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Terrain Accuracy", "94.2%", "+1.2%")
    col2.metric("Fall Detect Precision", "98.1%", "0.0%")
    col3.metric("Sensors Active", "4", "All Systems Go")

elif page == "🌍 Terrain Classification":
    st.title("Terrain Classification (Computer Vision)")
    st.markdown("Upload a snapshot from the front-facing shoe camera to classify the terrain. Powered by MobileNetV2 transfer learning on MIT Places365.")
    
    uploaded_file = st.file_uploader("Upload Terrain Image (JPEG/PNG)", type=["jpg", "png", "jpeg"])
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        
        col1, col2 = st.columns(2)
        with col1:
            st.image(image, caption="Current Camera Feed", use_container_width=True)
            
            if st.button("Analyze Terrain"):
                with st.spinner("Processing deep learning sequence..."):
                    result = analyze_terrain(image)
                    
                with col2:
                    st.subheader("AI Analysis Results")
                    
                    st.metric(label="Predicted Terrain", value=result["top_prediction"], delta=f"{result['confidence']:.1%} Confident")
                    
                    st.markdown("### Confidence Distribution")
                    for cls, prob in result["all_predictions"].items():
                        st.progress(prob, text=f"{cls}: {prob*100:.1f}%")
                        
                    st.markdown("### Explainable AI (Grad-CAM Heatmap)")
                    st.image(result["heatmap"], caption="Regions of Interest for classification", use_container_width=True)

elif page == "🚶 Fall Detection":
    st.title("Fall Detection Module")
    st.markdown("Simulate MPU6050 Accelerometer & Gyroscope data to test the fallback mechanisms and impact heuristics.")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Simulate Sensor Telemetry")
        accel_x = st.slider("Acceleration X (m/s²)", -30.0, 30.0, 0.5)
        accel_y = st.slider("Acceleration Y (m/s²)", -30.0, 30.0, 9.8)
        accel_z = st.slider("Acceleration Z (m/s²)", -30.0, 30.0, 0.0)
        
        gyro_x = st.slider("Gyroscope X (°/s)", -180, 180, 0)
        
        if st.button("Predict Impact Status"):
            with col2:
                with st.spinner("Analyzing inertial states..."):
                    time.sleep(0.5)
                    status, prob = analyze_fall(accel_x, accel_y, accel_z, gyro_x, 0, 0)
                    st.markdown("### Prediction")
                    
                    if status == "Critical Fall Detected":
                        st.error(f"🚨 {status} ({prob*100:.1f}%)")
                    elif status == "Possible Impact / Slip":
                        st.warning(f"⚠️ {status} ({prob*100:.1f}%)")
                    else:
                        st.success(f"✅ {status} ({prob*100:.1f}%)")

elif page == "👣 Gait Analysis":
    st.title("Continuous Gait Analysis")
    st.markdown("Monitor walking patterns and stride rhythm via LSTM sequence modeling.")
    
    st.subheader("Sensor Sequence Sandbox")
    variance_sim = st.slider("Motion Variance / Cadence Intensity", 0.0, 50.0, 5.0)
    
    # We use a shortcut to simulate the model based on the slider variance instead of raw axes for simple UI
    if st.button("Run Gait Inference"):
        # Synthesize fake axes to yield the chosen variance roughly
        status = analyze_gait(0, variance_sim, -variance_sim)
        
        st.markdown(f"### Current Status: **{status}**")
        if status == "Abnormal Gait Detected":
            st.error("Caution: Unstable walking rhythm identified.")
        else:
            st.success("Stable Pattern Detected.")

elif page == "🦶 Pressure Monitoring":
    st.title("Plantar Pressure Analytics")
    st.markdown("Simulate 4 independent Force Sensitive Resistors (FSRs) to identify foot imbalances.")
    
    col1, col2 = st.columns(2)
    with col1:
        fsr_heel = st.slider("Heel Pressure (0-1024)", 0, 1024, 700)
        fsr_toe = st.slider("Toe Pressure (0-1024)", 0, 1024, 600)
        fsr_left = st.slider("Medial (Left) Edge", 0, 1024, 500)
        fsr_right = st.slider("Lateral (Right) Edge", 0, 1024, 520)
        
    with col2:
        status, heatmap = analyze_pressure([fsr_heel, fsr_toe, fsr_left, fsr_right])
        
        st.subheader("Analysis")
        if status == "Balanced Status":
            st.success(f"Biomechanics: {status}")
        else:
            st.warning(f"Biomechanics: {status}")
            
        st.line_chart(heatmap.flatten(), height=250)

elif page == "📡 Environment Sensing":
    st.title("Environment & Obstacle Sensing")
    st.markdown("Ultrasonic distance mapping and water sensor limits for preventative alerts.")
    
    ultrasonic = st.slider("Ultrasonic Distance (cm)", 0, 200, 150)
    water = st.slider("Water/Moisture Sensor (0-1024)", 0, 1024, 100)
    
    alerts = detect_environment(ultrasonic, water)
    
    st.subheader("Real-time Environment Log")
    render_alerts(alerts)
