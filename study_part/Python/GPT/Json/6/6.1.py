import json

data={
    "name": "Pranjal",
    'skills':[
        "Python",
        'FastAPI'
    ]
}
with open("data.json", "w") as file:
    json.dump(data, file, indent=4)
    