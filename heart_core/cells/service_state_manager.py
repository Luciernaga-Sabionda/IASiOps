# State Manager - Heart Core
class StateManager:
    def __init__(self):
        self.states = {}

    def update_state(self, asset_id, data):
        self.states[asset_id] = data

    def get_state(self, asset_id):
        return self.states.get(asset_id, {})

if __name__ == "__main__":
    sm = StateManager()
    sm.update_state('turbina1', {'status': 'running'})
    print(sm.get_state('turbina1'))