import os
import requests
import json
from pathlib import Path


END_POINT = 'https://api.aviationstack.com/v1'
API_KEY = os.getenv('API_KEY')

if not API_KEY:
    raise RuntimeError("Missing API_KEY environment variable")

endpoints = [
    "flights",
    "airports",
    "airlines",
    "airplanes",
    "aircraft_types",
    "cities",
    "countries",
    "taxes",
]


params = {
  'access_key': API_KEY,
  'limit': 100,
  'offset': 100
}

for endpoint in endpoints:
    print(f"Going through {endpoint}...")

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

    print(f" {len(new_items)} new records added to {filename}")
