
import requests

server_url = "http://localhost:8080"

def call_add(a, b):
    endpoint = f"{server_url}/tool/add"
    payload = {"a": a, "b": b}
    response = requests.post(endpoint, json=payload)
    return response.json()

result = call_add(3, 5)
print("The sum is:", result)

