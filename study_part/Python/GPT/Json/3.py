import json

data={
    "Name": "Pranjal",
    "age":90
}

print(
    json.dumps(
        data,
        indent=4
    )
)