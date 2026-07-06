import requests
headers = {
    "Authorization": "Bearer TOKEN123",
    "Content-Type": "application/json"
}

response= requests.get(
    "https://api.example.com/users",
    headers=headers 
)
