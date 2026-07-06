import requests

payload= {
    "title": "Hellooo nigger!",
    "body": "Testing API",
    "userId": 1
}

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=payload
)

print(response.json())
