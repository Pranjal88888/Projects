import json

with open("data.json") as file:
    data=json.load(file)

print(data["name"])
print(data["skills"])
