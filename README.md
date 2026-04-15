---
title: IntelliStride AI
emoji: 👟
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.42.0
app_file: app/streamlit_app.py
pinned: false
---

# IntelliStride: AI Smart-Shoe System 👟

IntelliStride is an intelligent smart-shoe system designed to enhance user safety through **terrain classification**, **fall detection**, and **sensor-driven biomechanical insights**. It integrates deep learning algorithms and multiple rule-based heuristic alerts, making it ideal for monitoring the well-being of the elderly, visually impaired, or individuals requiring continuous gait analysis.

## Features & Core AI Modules

- **🌍 Terrain Classification**: Uses a MobileNetV2 architecture trained on the **MIT Places365 Dataset (from Kaggle)** to classify the ground surface (e.g., Asphalt, Grass, Sand, Stairs). Provides explainable AI outputs via Grad-CAM heatmaps.
- **🚶 Fall Detection**: Analyzes MPU6050 Accelerometer and Gyroscope patterns to predict impacts using ML (Random Forest/LSTM equivalents).
- **👣 Gait Recognition**: Captures walking sequence variance and cadence to identify abnormal strides.
- **🦶 Pressure Analysis**: Identifies plantar pressure imbalances via mock Force Sensitive Resistors (FSR).
- **📡 Environment Detection**: Warns of wet surfaces and obstacles using threshold rules.

## Project Structure

```
IntelliStride-AI/
│── app/
│   └── streamlit_app.py          # Main Streamlit dashboard
│
│── models/                       # Trained Deep Learning / ML model weights (.h5, .pkl)
│── notebooks/                    # Jupyter notebooks for model training / data processing
│── datasets/                     # Directory for Kaggle downloads (e.g., MIT Places365)
│── utils/
│   ├── mock_models.py            # AI simulation logic for the MVP / UI preview
│   └── ui_components.py          # Custom CSS for the dashboard
│
│── assets/                       # Image assets for the README and UI
│── requirements.txt              # Dependency stack
│── README.md                     # This file
```

## Running the Application Locally

1. Create a virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Launch the Streamlit application:
   ```bash
   streamlit run app/streamlit_app.py
   ```

## Cloud Deployment workflow
This project is configured for seamless deployment on **Streamlit Community Cloud**.
1. Push this repository to your GitHub account.
2. Sign in to Streamlit Community Cloud and click "New App".
3. Point to this repository and select `app/streamlit_app.py` as the entry point.
4. Deploy!

*(Note: The current iteration utilizes simulated mock models for the user interface out-of-the-box. Follow the notebook training pipelines, adjust path outputs to `models/`, and swap the import calls in `app/streamlit_app.py` when deep model convergence is complete.)*
