import random
import time
import numpy as np
from PIL import Image

TERRAIN_CLASSES = [
    "Asphalt", "Grass", "Sand", "Gravel", "Stairs", "Mud", "Indoor Floor", "Uneven Terrain"
]

def analyze_terrain(image, simulate_delay=True):
    """Mocks the output of a MobileNetV2 model for terrain classification."""
    if simulate_delay:
        time.sleep(1.5)  # Simulate model inference time
    
    # Generate mock probabilities summing to 1
    probs = np.random.dirichlet(np.ones(len(TERRAIN_CLASSES)), size=1)[0]
    results = {
        cls: float(prob) for cls, prob in zip(TERRAIN_CLASSES, probs)
    }
    
    # Get top prediction
    top_class = max(results, key=results.get)
    confidence = results[top_class]
    
    # Generate mock Grad-CAM heatmap overlay (just random noise over the image)
    if isinstance(image, Image.Image):
        heatmap = np.random.randint(0, 255, (image.size[1], image.size[0], 4), dtype=np.uint8)
        # Add some transparency
        heatmap[:, :, 3] = 120 
        heatmap_img = Image.fromarray(heatmap, mode='RGBA')
        img_rgba = image.convert("RGBA")
        overlay_img = Image.alpha_composite(img_rgba, heatmap_img)
    else:
        overlay_img = None

    # Filter top 3 for cleaner UI
    top_3 = dict(sorted(results.items(), key=lambda item: item[1], reverse=True)[:3])

    return {
        "top_prediction": top_class,
        "confidence": confidence,
        "all_predictions": top_3,
        "heatmap": overlay_img
    }

def analyze_fall(accel_x, accel_y, accel_z, gyro_x, gyro_y, gyro_z):
    """Mocks Random Forest/LSTM fall detection from MPU6050 data."""
    # Simple threshold-based simulation: if sudden spike in Z axis
    magnitude = np.sqrt(accel_x**2 + accel_y**2 + accel_z**2)
    if magnitude > 25.0:  # Arbitrary high impact threshold
        return "Critical Fall Detected", 0.98
    elif magnitude > 15.0:
        return "Possible Impact / Slip", 0.75
    else:
        return "Normal Movement", np.random.uniform(0.8, 0.99)

def analyze_gait(accel_x, accel_y, accel_z):
    """Mocks LSTM Gait Recognition."""
    variance = np.var([accel_x, accel_y, accel_z])
    if variance < 2.0:
        return "Standing"
    elif variance < 10.0:
        return "Walking"
    elif variance < 30.0:
        return "Running"
    else:
        return "Abnormal Gait Detected"

def analyze_pressure(fsr_values):
    """Mocks Logistic Regression pressure analysis from 4 FSR sensors."""
    # fsr_values: List of 4 floats (Heel, Toe, Left, Right)
    avg_pressure = sum(fsr_values) / len(fsr_values)
    imbalance = abs(fsr_values[2] - fsr_values[3]) + abs(fsr_values[0] - fsr_values[1])
    
    status = "Balanced Status"
    if imbalance > 40:
        status = "Severe Pronation/Supination"
    elif imbalance > 20:
        status = "Mild Imbalance"
    
    # Generate a 2D array representing heat map of pressure over foot (mock)
    heatmap_data = np.random.rand(10, 10) * avg_pressure
    return status, heatmap_data

def detect_environment(ultrasonic_distance, water_sensor):
    """Rule-based obstacle and wet surface detection."""
    alerts = []
    if ultrasonic_distance < 30.0:
        alerts.append("Obstacle Proximity Warning (<30cm)")
    
    if water_sensor > 500: # Assuming 0-1024 analog
        alerts.append("Wet Surface Detected (Slip Hazard)")
        
    return alerts if alerts else ["Path Clear"]
