import pytest
from lungs_ingestion.cells.validator import validate_data
from heart_core.cells.service_state_manager import StateManager
from brain_prm_gpr.cells.agent_risk_detector import detect_risk

def test_data_validation():
    valid_data = {'timestamp': '2023-01-01', 'value': 100}
    invalid_data = {'value': 100}  # Missing timestamp

    assert validate_data(valid_data) == True
    assert validate_data(invalid_data) == False

def test_state_manager():
    sm = StateManager()
    sm.update_state('asset1', {'status': 'ok'})
    assert sm.get_state('asset1') == {'status': 'ok'}
    assert sm.get_state('nonexistent') == {}

def test_risk_detection():
    low_risk_data = {'temperature': 70}
    high_risk_data = {'temperature': 90}

    assert detect_risk(low_risk_data)['risk'] == 'low'
    assert detect_risk(high_risk_data)['risk'] == 'high'

if __name__ == "__main__":
    pytest.main([__file__])