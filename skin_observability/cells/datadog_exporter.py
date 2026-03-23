# Datadog Exporter - Skin Observability
import requests

def export_metric(metric_name, value, tags):
    # Export simulation to Datadog
    payload = {
        'metric': metric_name,
        'value': value,
        'tags': tags
    }
    # requests.post('https://api.datadoghq.com/api/v1/series', json=payload)
    print(f"Exporting: {payload}")

if __name__ == "__main__":
    export_metric('latency', 150, ['service:iasiops'])