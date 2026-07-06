import json

data={
    "name": "Pranjal",
    "age": 30
}

with open("user.json", "w") as file:
    json.dump(data, file)
    