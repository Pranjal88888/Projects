import requests 

data = {
    "id": 1,
    "title": "Udated nigger",
    "body": "New bodyyy",
    "userId": 1
}

response = requests.put(
    "https://jsonplaceholder.typicode.com/posts/1",
    json=data
)
print(response.json())
