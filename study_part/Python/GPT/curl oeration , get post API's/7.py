import requests
params = {
    "page": 1,
    "limit" : 10,
}

response=requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params=params
)

print(response.status_code)   # e.g. 200 = OK, 400 = bad request
print(response.text)        # raw response
