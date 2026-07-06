import requests

response = requests.get(url)

data=response.json()

print(data["name"])
