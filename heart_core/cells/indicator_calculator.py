# Indicator Calculator - Heart Core
def calculate_health_index(data):
    # Basic Health Index logic
    efficiency = data.get('efficiency', 0)
    return min(100, efficiency * 1.2)  # Example

if __name__ == "__main__":
    hi = calculate_health_index({'efficiency': 80})
    print(f"Health Index: {hi}")