# Event Bus - Nervous System
class EventBus:
    def __init__(self):
        self.listeners = {}

    def subscribe(self, event_type, callback):
        if event_type not in self.listeners:
            self.listeners[event_type] = []
        self.listeners[event_type].append(callback)

    def publish(self, event_type, data):
        if event_type in self.listeners:
            for cb in self.listeners[event_type]:
                cb(data)

if __name__ == "__main__":
    bus = EventBus()
    bus.subscribe('alert', lambda d: print(f"Alert: {d}"))
    bus.publish('alert', 'High risk detected')