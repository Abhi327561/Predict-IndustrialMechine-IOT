import numpy as np
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

class FailurePredictionService:
    def __init__(self):
        # In a real scenario, we would load a pre-trained Keras/PyTorch model here
        # self.model = load_model('anomaly_model.h5')
        self.history = []
        self.max_history = 1000

    def add_data_point(self, data: Dict):
        """Add a sensor data point to the history."""
        self.history.append(data)
        if len(self.history) > self.max_history:
            self.history.pop(0)

    def predict_failure_probability(self, current_data: Dict) -> float:
        """
        Calculate failure probability using a simulated Deep Learning approach.
        Uses time-series deviation and trend analysis.
        """
        if not self.history or len(self.history) < 10:
            return 0.05 # Baseline risk

        # Extract recent values for vibration and temperature
        vibrations = [d.get('vibration', 0) for d in self.history[-50:]]
        temperatures = [d.get('temperature', 0) for d in self.history[-50:]]
        
        # Simulated "model features"
        current_vib = current_data.get('vibration', 0)
        current_temp = current_data.get('temperature', 0)
        
        vib_mean = np.mean(vibrations)
        vib_std = np.std(vibrations) + 0.001
        
        # Z-score represents anomaly detection
        z_score = abs(current_vib - vib_mean) / vib_std
        
        # Probability calculation (simulated sigmoid)
        prob = 1 / (1 + np.exp(-(z_score - 2.5)))
        
        # Add temperature factor (thermal stress increases failure risk)
        temp_factor = 0
        if current_temp > 65: # High temperature threshold
            temp_factor = (current_temp - 65) / 100
            
        final_prob = min(0.99, prob + temp_factor)
        
        logger.info(f"Prediction: Z-Score={z_score:.2f}, Final Probability={final_prob:.2f}")
        return float(final_prob)

    def get_anomaly_alerts(self, current_data: Dict) -> List[Dict]:
        """Detect anomalies and return alert objects."""
        prob = self.predict_failure_probability(current_data)
        alerts = []
        
        if prob > 0.7:
            alerts.append({
                "type": "CRITICAL",
                "sensor": "Vibration",
                "message": f"High vibration anomaly detected ({current_data.get('vibration')} mm/s). Failure imminent.",
                "probability": prob
            })
        elif prob > 0.4:
            alerts.append({
                "type": "WARNING",
                "sensor": "Temperature",
                "message": f"Elevated thermal stress detected ({current_data.get('temperature')}°C).",
                "probability": prob
            })
            
        return alerts

prediction_service = FailurePredictionService()
