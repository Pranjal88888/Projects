import json

json_string='''
{
    "name": "Pranjal",
    "age": 59
}
'''
data=json.loads(json_string)

print(data)
print(type(data))
