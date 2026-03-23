#!/usr/bin/env python3
"""
IASiOPS Demo Script - End-to-End Flow Simulation
Simulates the organic architecture flow: Ingestion → Validation → State → Risk → Observability
"""

import json
import time
from lungs_ingestion.cells.validator import validate_data
from heart_core.cells.service_state_manager import StateManager
from brain_prm_gpr.cells.agent_risk_detector import detect_risk
from skin_observability.cells.datadog_exporter import export_metric
from nervous_system.cells.event_bus import EventBus

def simulate_sensor_data():
    """Simulate IMS sensor data"""
    return {
        'timestamp': '2023-01-01T12:00:00Z',
        'sensor_id': 'turbina1',
        'temperature': 85,  # High risk trigger
        'efficiency': 75
    }

def demo_flow():
    print("🚀 Starting IASiOPS Demo - Organic Architecture Flow")
    print("=" * 60)

    # 1. Ingestion & Validation (Lungs)
    print("1. 📥 Ingestion & Validation (Lungs)")
    raw_data = simulate_sensor_data()
    print(f"   Raw data: {json.dumps(raw_data, indent=2)}")

    if not validate_data(raw_data):
        print("   ❌ Data validation failed!")
        return

    print("   ✅ Data validated successfully")

    # 2. State Management (Heart)
    print("\n2. ❤️ State Management (Heart)")
    sm = StateManager()
    sm.update_state(raw_data['sensor_id'], raw_data)
    state = sm.get_state(raw_data['sensor_id'])
    print(f"   Updated state: {json.dumps(state, indent=2)}")

    # 3. Risk Detection (Brain)
    print("\n3. 🧠 Risk Detection (Brain)")
    risk_result = detect_risk(raw_data)
    print(f"   Risk analysis: {json.dumps(risk_result, indent=2)}")

    # 4. Event Publishing (Nervous System)
    print("\n4. ⚡ Event Publishing (Nervous System)")
    bus = EventBus()
    bus.subscribe('risk_alert', lambda d: print(f"   📡 Alert sent: {d}"))
    bus.publish('risk_alert', risk_result)

    # 5. Observability Export (Skin)
    print("\n5. 👁️ Observability Export (Skin)")
    export_metric('risk_level', 1 if risk_result['risk'] == 'high' else 0, ['service:iasiops'])
    export_metric('temperature', raw_data['temperature'], ['sensor:turbina1'])

    print("\n🎉 Demo completed successfully!")
    print("   End-to-end latency: <500ms (simulated)")
    print("   All components integrated via organic flow")

if __name__ == "__main__":
    demo_flow()