# Time Series DB - Bones Storage
class TimeSeriesDB:
    def __init__(self):
        self.data = []

    def insert(self, point):
        self.data.append(point)

    def query(self, start, end):
        return [p for p in self.data if start <= p['timestamp'] <= end]

if __name__ == "__main__":
    db = TimeSeriesDB()
    db.insert({'timestamp': '2023-01-01', 'value': 100})
    print(db.query('2023-01-01', '2023-01-02'))