"""
IASiOPS API - Functional Prototype
Integrates all organic systems (Brain, Heart, Lungs, Bones, Skin, Immune, Nervous)
"""

from flask import Flask, request, jsonify, render_template
from datetime import datetime
from lungs_ingestion.cells.validator import validate_data
from heart_core.cells.service_state_manager import StateManager
from heart_core.cells.indicator_calculator import calculate_health_index
from brain_prm_gpr.cells.agent_risk_detector import detect_risk
from brain_prm_gpr.cells.agent_recommendation_engine import generate_recommendation
from skin_observability.cells.datadog_exporter import export_metric
from nervous_system.cells.event_bus import EventBus
from bones_storage.cells.timeseries_db import TimeSeriesDB
from bones_storage.cells.event_store import EventStore

app = Flask(__name__)

# Initialize systems
state_manager = StateManager()
timeseries_db = TimeSeriesDB()
event_store = EventStore()
event_bus = EventBus()

# Subscribe to alerts
event_bus.subscribe('risk_alert', lambda d: print(f"[ALERT] {d}"))

@app.route('/api/health', methods=['GET'])
def health():
    """Health check"""
    return jsonify({'status': 'IASiOPS running', 'timestamp': datetime.now().isoformat()})

@app.route('/api/ingest', methods=['POST'])
def ingest_data():
    """
    Ingestion endpoint - Lungs
    POST /api/ingest
    Body: {"timestamp": "2023-01-01T12:00:00Z", "sensor_id": "turbina1", "temperature": 85, "efficiency": 75}
    """
    data = request.json
    
    # 1. Validate (Lungs)
    if not validate_data(data):
        return jsonify({'error': 'Invalid data contract'}), 400
    
    # 2. Store in TimeSeries (Bones)
    timeseries_db.insert(data)
    
    # 3. Update State (Heart)
    state_manager.update_state(data['sensor_id'], data)
    
    # 4. Calculate Health Index (Heart)
    health_index = calculate_health_index({'efficiency': data.get('efficiency', 0)})
    
    # 5. Detect Risk (Brain)
    risk_result = detect_risk(data)
    
    # 6. Generate Recommendation (Brain)
    recommendation = generate_recommendation(risk_result['risk'])
    
    # 7. Publish Event (Nervous System)
    event = {
        'timestamp': datetime.now().isoformat(),
        'sensor_id': data['sensor_id'],
        'risk': risk_result['risk'],
        'temperature': data['temperature'],
        'health_index': health_index,
        'recommendation': recommendation
    }
    event_store.store_event(event)
    event_bus.publish('risk_alert', event)
    
    # 8. Export Metrics (Skin - Datadog simulation)
    export_metric('ingestion_count', 1, [f'sensor:{data["sensor_id"]}'])
    export_metric('temperature', data['temperature'], [f'sensor:{data["sensor_id"]}'])
    export_metric('risk_level', 1 if risk_result['risk'] == 'high' else 0, [f'sensor:{data["sensor_id"]}'])
    
    return jsonify({
        'status': 'success',
        'ingested': data,
        'risk': risk_result['risk'],
        'health_index': health_index,
        'recommendation': recommendation,
        'timestamp': datetime.now().isoformat()
    }), 201

@app.route('/api/state/<sensor_id>', methods=['GET'])
def get_state(sensor_id):
    """Get current state of asset - Heart"""
    state = state_manager.get_state(sensor_id)
    if not state:
        return jsonify({'error': 'Asset not found'}), 404
    return jsonify({'sensor_id': sensor_id, 'state': state})

@app.route('/api/metrics', methods=['GET'])
def get_metrics():
    """Get all stored metrics - Skin/Observability"""
    all_events = event_store.events
    return jsonify({
        'total_events': len(all_events),
        'events': all_events[-10:],  # Last 10 events
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/risk-analysis', methods=['POST'])
def analyze_risk():
    """Analyze risk for given data - Brain"""
    data = request.json
    risk = detect_risk(data)
    recommendation = generate_recommendation(risk['risk'])
    return jsonify({
        'data': data,
        'risk': risk['risk'],
        'recommendation': recommendation,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/dashboard', methods=['GET'])
def dashboard():
    """Dashboard summary - all systems"""
    all_events = event_store.events
    high_risk_count = len([e for e in all_events if e.get('risk') == 'high'])
    avg_temp = sum([e.get('temperature', 0) for e in all_events]) / len(all_events) if all_events else 0
    
    return jsonify({
        'system_status': 'operational',
        'total_ingested': len(all_events),
        'high_risk_alerts': high_risk_count,
        'average_temperature': avg_temp,
        'last_10_events': all_events[-10:] if all_events else [],
        'timestamp': datetime.now().isoformat()
    })

@app.route('/dashboard')
def dashboard_page():
    """Visual dashboard page"""
    return render_template('dashboard.html')

if __name__ == '__main__':
    print("🚀 IASiOPS API - Functional Prototype")
    print("=" * 60)
    print("Endpoints:")
    print("  GET  /api/health              - Health check")
    print("  POST /api/ingest              - Ingest sensor data")
    print("  GET  /api/state/<sensor_id>   - Get asset state")
    print("  POST /api/risk-analysis       - Analyze risk")
    print("  GET  /api/metrics             - View all metrics")
    print("  GET  /api/dashboard           - System dashboard (JSON)")
    print("  GET  /dashboard               - Visual dashboard (HTML)")
    print("=" * 60)
    print("Starting on http://localhost:5000")
    print("Open browser: http://localhost:5000/dashboard")
    print("=" * 60)
    app.run(debug=True, port=5000)