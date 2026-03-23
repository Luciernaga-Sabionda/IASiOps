# Data Validator - Lungs Ingestion
def validate_data(data):
    required = ['timestamp', 'value']
    for field in required:
        if field not in data:
            return False
    return True

if __name__ == "__main__":
    valid = validate_data({'timestamp': '2023-01-01', 'value': 100})
    print("Valid" if valid else "Invalid")