import json

# 1. Sample Nested JSON Dataset (3 cities)
json_data = """
[
    {"city": "Kochi", "weather": {"temp": 31.5, "humidity": 78}},
    {"city": "Delhi", "weather": {"temp": 24.0, "humidity": 55}},
    {"city": "Mumbai", "weather": {"temp": 29.0, "humidity": 82}}
]
"""

# 2. Parse JSON string into Python objects
cities = json.loads(json_data)

# 3. Tabular Output
print("City\t\tTemperature(C)\tHumidity(%)")
print("-" * 44)

total_temp = 0
for c in cities:
    name = c["city"]
    temp = c["weather"]["temp"]
    humidity = c["weather"]["humidity"]
    
    print(f"{name:<16}{temp:<16}{humidity}")
    total_temp += temp

# 4. Summarized Weather Report
avg_temp = total_temp / len(cities)
print("-" * 44)
print("Total Cities Processed :", len(cities))
print("Average Temperature    :", round(avg_temp, 2), "°C")
