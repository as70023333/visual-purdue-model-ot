#!/usr/bin/env python3
# device_classifier.py
# A simple script to classify OT assets into Purdue Model levels.

def classify_device(device_name, device_type):
    """Returns the Purdue Level based on device type."""
    
    ot_assets = {
        "sensor": 0, "actuator": 0, "valve": 0,
        "plc": 1, "rtu": 1, "relay": 1,
        "hmi": 2, "scada": 2, "ics": 2,
        "historian": 3, "engineering": 3, "domain_controller": 3,
        "erp": 4, "email": 4, "workstation": 4
    }
    
    # Clean input and find match
    clean_type = device_type.lower().strip()
    level = ot_assets.get(clean_type, "Unknown / IT Network")
    
    return f"🖥️ {device_name} ({device_type}) ➔ Purdue Level {level}"

# Mock data to test the script
mock_devices = [
    ("Pump_Station_A", "Sensor"),
    ("Main_Assembly_Line", "PLC"),
    ("Control_Room_Display", "HMI"),
    ("OT_Historian_DB", "Historian"),
    ("Corporate_Finance", "ERP")
]

print("--- OT Asset Purdue Classifier ---")
for name, dtype in mock_devices:
    print(classify_device(name, dtype))
