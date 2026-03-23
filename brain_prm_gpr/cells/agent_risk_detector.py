# Risk Detector Agent - Brain PRM/GPR
import json

def detect_risk(data):
    # Basic risk logic (rules v1)
    if data['temperature'] > 80:
        return {'risk': 'high', 'action': 'alert'}
    return {'risk': 'low', 'action': 'monitor'}

# Trigger: on merge_request
if __name__ == "__main__":
    sample_data = {'temperature': 85}
    result = detect_risk(sample_data)
    print(json.dumps(result))