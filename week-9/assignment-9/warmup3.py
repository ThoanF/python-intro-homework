# Warmup 3: Loop Through a JSON List

import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTIRES_API_KEY and try again.")
    exit()

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
headers = {"Authorization": f"Bearer {API_KEY}"}
response = requests.get(url, headers=headers)
data = response.json()

countires = data["data"]["objects"]

for country in countires[:10]:
   print(country["names"]["common"])
