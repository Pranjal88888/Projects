import json

data={
    "name": "Pranjal",
    "age": 29
}

json_string=json.dumps(data)

print(json_string)
print(type(json_string))
