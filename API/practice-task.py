import requests

url = "https://api.github.com/users/krisha-kalal/repos"
response = requests.get(url)
print(f"Status Code: {response.status_code}")

if(response.status_code==200):
    repos = response.json()
    print(f"Total repositories found: {len(repos)}")
    for i in repos:
        name = i["name"]
        print(f"{name}")
else:
    print("Failed to fetch data:", response.json().get("message"))

# Checkpoint: Which HTTP method reads data, which creates it, and where does an API key normally go? 
# 1. GET method, 2. POST method, 3. An API key is normally included in the request headers or as a query parameter.