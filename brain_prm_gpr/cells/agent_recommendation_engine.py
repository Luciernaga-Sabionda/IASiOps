# Recommendation Engine - Brain PRM/GPR
def generate_recommendation(risk_level):
    if risk_level == 'high':
        return "Reduce load on hydroelectric turbine"
    return "Maintain normal operation"

if __name__ == "__main__":
    rec = generate_recommendation('high')
    print(rec)