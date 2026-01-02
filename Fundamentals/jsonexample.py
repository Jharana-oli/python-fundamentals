import json
cities = {
    "Kathmandu": 1000000,
    "Pokhara": 500000,
    "Lalitpur": 300000
}
with open("Fundamentals\cities.json", "w") as file:
    json.dump(cities, file)
with open("Fundamentals\cities.json", "r") as file:
    data = json.load(file)
print("Cities and populations:")
for city, population in data.items():
    print(city, ":", population)
new_city = input("Enter new city: ")
new_population = int(input("Enter population: "))
data[new_city] = new_population
with open("Fundamentals\cities.json", "w") as file:
    json.dump(data, file, indent=4)
print("JSON file updated successfully")
