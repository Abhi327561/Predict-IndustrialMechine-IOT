import json
import logging
import paho.mqtt.client as mqtt
from app.core.config import settings
from app.services.prediction_service import prediction_service

logger = logging.getLogger(__name__)

class MQTTService:
    def __init__(self):
        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.latest_data = {}
        self.active_alerts = []

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            logger.info("Connected to HiveMQ Broker!")
            client.subscribe(settings.mqtt_topic)
        else:
            logger.error(f"Failed to connect to MQTT Broker, return code {rc}")

    def on_message(self, client, userdata, msg):
        try:
            payload = json.loads(msg.payload.decode())
            self.latest_data = payload
            
            # Feed data to DL prediction service
            prediction_service.add_data_point(payload)
            self.active_alerts = prediction_service.get_anomaly_alerts(payload)
            
            logger.info(f"Received MQTT message and updated predictions. Alerts: {len(self.active_alerts)}")
        except Exception as e:
            logger.error(f"Error parsing MQTT message: {e}")

    def start(self):
        if settings.mqtt_username and settings.mqtt_password:
            self.client.username_pw_set(settings.mqtt_username, settings.mqtt_password)
        
        if settings.mqtt_use_tls:
            self.client.tls_set()

        try:
            self.client.connect(settings.mqtt_host, settings.mqtt_port, 60)
            self.client.loop_start()
        except Exception as e:
            logger.error(f"Could not start MQTT client: {e}")

    def stop(self):
        self.client.loop_stop()
        self.client.disconnect()

    def get_latest_telemetry(self):
        if not self.latest_data:
            return []
            
        # Transform flat MQTT dict into the list format expected by the frontend
        # Assuming payload: {"sound": 45, "vibration": 0.5, "temperature": 42}
        formatted = [
            {
                "id": "sound",
                "name": "Sound Level",
                "value": self.latest_data.get("sound", 0),
                "unit": "dB",
                "threshold": 85,
                "series": [0] * 20, # Placeholder series
                "anomaly_count": 0
            },
            {
                "id": "vibration",
                "name": "Vibration Velocity",
                "value": self.latest_data.get("vibration", 0),
                "unit": "mm/s",
                "threshold": 3.5,
                "series": [0] * 20,
                "anomaly_count": 0
            },
            {
                "id": "temp",
                "name": "Chassis Temperature",
                "value": self.latest_data.get("temperature", 0),
                "unit": "°C",
                "threshold": 70,
                "series": [0] * 20,
                "anomaly_count": 0
            }
        ]
        
        # Add alerts if any
        if self.active_alerts:
            for sensor in formatted:
                sensor['alerts'] = self.active_alerts
                
        return formatted

mqtt_service = MQTTService()
