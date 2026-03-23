# Webhook Handlers - Nervous System
def handle_webhook(payload):
    # Process webhook from Datadog or GitLab
    if payload.get('event') == 'alert':
        print("Processing alert")
    return {'status': 'ok'}

if __name__ == "__main__":
    response = handle_webhook({'event': 'alert', 'message': 'Test'})
    print(response)