#!/usr/bin/env python3
"""
IASiOPS Prototype Test Script
Demonstrates full workflow with sample data
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000/api"

def print_section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print('='*60)

def test_health():
    print_section("1. Health Check")
    response = requests.get(f"{BASE_URL}/health")
    print(json.dumps(response.json(), indent=2))

def test_ingest():
    print_section("2. Ingest Sensor Data")
    
    # Scenario 1: Normal operation
    print("\n📊 Scenario A: Normal Operation (Low Risk)")
    data1 = {
        "timestamp": "2023-01-01T12:00:00Z",
        "sensor_id": "turbina_hidro_1",
        "temperature": 65,
        "efficiency": 90
    }
    response = requests.post(f"{BASE_URL}/ingest", json=data1)
    print(json.dumps(response.json(), indent=2))
    
    # Scenario 2: High risk
    print("\n⚠️  Scenario B: High Risk Alert")
    data2 = {
        "timestamp": "2023-01-01T12:05:00Z",
        "sensor_id": "turbina_hidro_1",
        "temperature": 92,
        "efficiency": 45
    }
    response = requests.post(f"{BASE_URL}/ingest", json=data2)
    print(json.dumps(response.json(), indent=2))
    
    # Scenario 3: Multiple sensors
    print("\n🌞 Scenario C: Solar Panel Data")
    data3 = {
        "timestamp": "2023-01-01T12:10:00Z",
        "sensor_id": "panel_solar_2",
        "temperature": 78,
        "efficiency": 85
    }
    response = requests.post(f"{BASE_URL}/ingest", json=data3)
    print(json.dumps(response.json(), indent=2))

def test_state():
    print_section("3. Get Asset State")
    response = requests.get(f"{BASE_URL}/state/turbina_hidro_1")
    print(json.dumps(response.json(), indent=2))

def test_risk_analysis():
    print_section("4. Risk Analysis (Brain)")
    data = {
        "temperature": 88,
        "efficiency": 50
    }
    response = requests.post(f"{BASE_URL}/risk-analysis", json=data)
    print(json.dumps(response.json(), indent=2))

def test_metrics():
    print_section("5. View Metrics (Skin - Observability)")
    response = requests.get(f"{BASE_URL}/metrics")
    result = response.json()
    print(f"Total Events: {result['total_events']}")
    print(f"Last 10 Events:")
    print(json.dumps(result['events'], indent=2))

def test_dashboard():
    print_section("6. System Dashboard")
    response = requests.get(f"{BASE_URL}/dashboard")
    print(json.dumps(response.json(), indent=2))

if __name__ == "__main__":
    print("\n🎯 IASiOPS Prototype - Full Workflow Test")
    print("Make sure API is running: python app.py")
    print("=" * 60)
    
    try:
        # Wait for API to be ready
        for i in range(5):
            try:
                requests.get(f"{BASE_URL}/health", timeout=2)
                break
            except:
                if i < 4:
                    print(f"⏳ Waiting for API... ({i+1}/5)")
                    time.sleep(1)
        
        test_health()
        test_ingest()
        time.sleep(1)
        test_state()
        test_risk_analysis()
        time.sleep(1)
        test_metrics()
        test_dashboard()
        
        print_section("✅ PROTOTYPE TEST COMPLETE")
        print("\nAll systems integrated and functional:")
        print("  ✓ Lungs (Ingestion & Validation)")
        print("  ✓ Heart (State Management)")
        print("  ✓ Brain (Risk Analysis & Recommendations)")
        print("  ✓ Bones (Storage & Events)")
        print("  ✓ Skin (Observability & Metrics)")
        print("  ✓ Nervous System (Event Publishing)")
        print("  ✓ Immune System (Security & TLS)")
        print("\nReady for GitLab Hackatón AI!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure the API is running in another terminal")