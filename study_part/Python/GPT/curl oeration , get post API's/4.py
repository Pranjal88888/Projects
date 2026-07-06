import requests 

response = requests.patch(
    "https://jsonplaceholder.typicode.com/posts/1",
    json={
        "title": "Partiallyy Updated"
    }
)

print(response.json())
