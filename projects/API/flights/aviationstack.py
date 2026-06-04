import os
import requests
import json
from pathlib import Path

# Continue fetching flights, airports, airlines, airplanes, cities...
# last offset = 'offset': 900
# Before END OF JUNE 2 more calls left. 

END_POINT = 'https://api.aviationstack.com/v1'
API_KEY = os.getenv('AVIATIONSTACK_API_KEY')

if not API_KEY:
    raise RuntimeError("Missing AVIATIONSTACK_API_KEY environment variable")
# if "Wrote records" < 100 then eliminate from request
endpoints = [
    "flights",
    "airports",
    "airlines",
    "airplanes",
    #"aircraft_types",
    "cities",
    #"countries",
    #"taxes",
]

# offset 100 intervals. 
params = {
  'access_key': API_KEY,
  'limit': 100,
  'offset': 900
}

for endpoint in endpoints:
    print(f"Fetching {endpoint}...")

    response = requests.get(
        f"{END_POINT}/{endpoint}",
        params=params,
        timeout=30,
    )

    response.raise_for_status()

    new_data = response.json()
    new_items = new_data.get("data", [])

    filename = Path(f"{endpoint}.json")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            saved_response = json.load(file)

    except FileNotFoundError:
        saved_response = {
            "pagination_history": [],
            "data": [],
        }

    saved_response["pagination_history"].append(new_data.get("pagination", {}))
    saved_response["data"].extend(new_items)

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(saved_response, file, indent=4, ensure_ascii=False)

    print(f"Wrote {len(new_items)} new records to {filename}")