import random

class DisasterEnvironment:
    def __init__(self):
        # 7 monitored locations with random names
        self.locations = [
            "Azure Coast", "Iron Port", "Green Valley", 
            "Neon Heights", "Dusty Outpost", "Riverside Zone", "Echo Peaks"
        ]
        
        # Disaster thresholds as per your README
        self.thresholds = {
            "seismic": 4.0,      # Magnitude
            "wind": 80.0,        # km/h
            "precip": 30.0,      # mm
            "water_level": 1.5,  # meters
            "temp_high": 45.0,   # Celsius
            "temp_low": -15.0,   # Celsius
            "air_quality": 300   # Index
        }

    def get_readings(self, location):
        """Generates realistic random environmental data for a location."""
        return {
            "temperature": round(random.uniform(-20, 50), 1),
            "humidity": round(random.uniform(10, 95), 1),
            "wind_speed": round(random.uniform(0, 120), 1),
            "precipitation": round(random.uniform(0, 50), 1),
            "seismic_activity": round(random.uniform(0.1, 7.5), 1),
            "water_level": round(random.uniform(0.1, 3.0), 1),
            "air_quality": round(random.uniform(20, 500), 0)
        }

    def evaluate_disaster(self, readings):
        """Calculates severity and disaster type based on readings."""
        event = None
        
        if readings["seismic_activity"] > self.thresholds["seismic"]:
            event = "EARTHQUAKE"
        elif readings["water_level"] > self.thresholds["water_level"] and readings["precipitation"] > 20:
            event = "FLOOD"
        elif readings["wind_speed"] > 100:
            event = "HURRICANE"
        elif readings["temperature"] > 40 and readings["humidity"] < 20:
            event = "WILDFIRE"
        elif readings["wind_speed"] > 90 and readings["air_quality"] > 400:
            event = "TORNADO"
        
        if event:
            # Calculate damage percentage (0-100%) and impact metrics
            damage_pct = round(random.uniform(10, 100), 2)
            severity = self._get_severity_label(damage_pct)
            return {
                "type": event,
                "severity": severity,
                "damage_pct": damage_pct,
                "affected_area": round(random.uniform(5, 500), 2),
                "casualties": int(damage_pct * random.uniform(1, 5))
            }
        return None

    def _get_severity_label(self, pct):
        """Maps damage percentage to one of the 5 severity levels."""
        if pct < 20: return "MINIMAL"
        if pct < 40: return "MODERATE"
        if pct < 60: return "SEVERE"
        if pct < 80: return "EXTREME"
        return "CATASTROPHIC"