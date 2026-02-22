# Constants for Disaster Thresholds [cite: 82, 88]
FIRE_TEMP_THRESHOLD = 45.0
FLOOD_LEVEL_THRESHOLD = 1.5

def get_disaster_triggers(readings):
    """
    Analyzes environmental readings to identify specific triggers.
    Focus: Fire Outbreaks and Floods. [cite: 102]
    """
    triggers = []
    
    # External Event: Temperature threshold exceeded [cite: 90]
    if readings.get("temperature", 0) > FIRE_TEMP_THRESHOLD:
        triggers.append("TRIGGER_FIRE")
    
    # External Event: Water levels rising [cite: 90]
    if readings.get("water_level", 0) > FLOOD_LEVEL_THRESHOLD:
        triggers.append("TRIGGER_FLOOD")
        
    return triggers
