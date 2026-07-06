import requests

try:
    response=requests.get(
        "https://api.example.com/users",
        timeout=5
    )

    response.raise_for_status()

    print(response.json())

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.HTTPError as e:
    print("HTTP Error: ", e)

except Exception as e:
    print("Error: ", e)
    