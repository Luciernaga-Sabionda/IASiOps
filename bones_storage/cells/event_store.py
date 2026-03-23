# Event Store - Bones Storage
class EventStore:
    def __init__(self):
        self.events = []

    def store_event(self, event):
        self.events.append(event)

    def get_events(self, event_type):
        return [e for e in self.events if e['type'] == event_type]

if __name__ == "__main__":
    es = EventStore()
    es.store_event({'type': 'alert', 'message': 'High risk'})
    print(es.get_events('alert'))