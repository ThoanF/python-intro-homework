# Warmup 2: Access Specfic JSON Fields

import requests

response = requests.get("https://api.agify.io/?name=michael")
data = response.json()

print("Name:", data["name"])
print("Predicted age:", data["age"])

birthday = data.get("birthday", "Not available")
print("Birthday:", birthday)
