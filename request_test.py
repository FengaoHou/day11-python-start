import requests

url = "https://example.com"

response = requests.get(url, verify=False)

print("Status code:", response.status_code)
print("Response length:", len(response.text))