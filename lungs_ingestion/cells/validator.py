# Data Validator - Lungs Ingestion
def validate_data(data):
    # Flexible validation: at least timestamp and sensor_id, plus one measurement
    required_base = ['timestamp', 'sensor_id']
    measurement_fields = ['value', 'temperature', 'efficiency', 'power']
    
    # Check base requirements
    for field in required_base:
        if field not in data:
            return False
    
    # Check at least one measurement field
    has_measurement = any(field in data for field in measurement_fields)
    return has_measurement

if __name__ == "__main__":
    valid1 = validate_data({'timestamp': '2023-01-01', 'sensor_id': 'test', 'value': 100})
    valid2 = validate_data({'timestamp': '2023-01-01', 'sensor_id': 'test', 'temperature': 80})
    print("Valid1:" if valid1 else "Invalid1:", valid1)
    print("Valid2:" if valid2 else "Invalid2:", valid2)