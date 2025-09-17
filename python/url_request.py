import requests

url = ""  # Replace with the actual URL

payload = {
  "data": {
    }
  }

headers = {
    "Content-Type": "application/vnd.api+json",
}

response = requests.post(url, json=payload, headers=headers)

print(response.status_code)
print(response.json)

