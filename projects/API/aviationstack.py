import os
import json
import requests
from pathlib import Path

BASE_URL = "https://api.aviationstack.com/v1"
API_KEY = os.getenv("AVIATIONSTACK_API_KEY")

LIMIT = 100

if not API_KEY:
    raise RuntimeError("Missing AVIATIONSTACK_API_KEY environment variable")

ENDPOINTS = ["flights", "airports", "airlines", "airplanes", "aircraft_types", "cities", "countries", "taxes"]


def fetch_all(endpoint: str) -> list[dict]:
    items: list[dict] = []
    offset = 0

    # While True: doesn't stop till API calls reach limit. 
    # Range or For Loop. fetch_some_particular()
    while True:
        params = {"access_key": API_KEY, "limit": LIMIT, "offset": offset}
        r = requests.get(f"{BASE_URL}/{endpoint}", params=params, timeout=30)
        r.raise_for_status()
        data = r.json()

        page_items = data.get("data", [])
        pag = data.get("pagination", {})
        count = int(pag.get("count", len(page_items)))
        total = int(pag.get("total", offset + count))

        if not page_items:
            break

        items.extend(page_items)
        offset += count
        if offset >= total:
            break

    return items


def main() -> None:
    for ep in ENDPOINTS:
        print(f"Fetching {ep}...")
        data = fetch_all(ep)
        Path(f"{ep}.json").write_text(json.dumps({"data": data}, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  saved {len(data)} new records")


if __name__ == "__main__":
    main()


###################################################################################################

# import os
# import requests
# import json
# from pathlib import Path
# 
# 
# END_POINT = 'https://api.aviationstack.com/v1'
# API_KEY = os.getenv('API_KEY')
# 
# if not API_KEY:
#     raise RuntimeError("Missing API_KEY environment variable")
# 
# endpoints = [
#     "flights",
#     "airports",
#     "airlines",
#     "airplanes",
#     "aircraft_types",
#     "cities",
#     "countries",
#     "taxes",
# ]
# 
# 
# params = {
#   'access_key': API_KEY,
#   'limit': 100,
#   'offset': 100
# }
# 
# for endpoint in endpoints:
#     print(f"Going through {endpoint}...")
# 
#     response = requests.get(
#         f"{END_POINT}/{endpoint}",
#         params=params,
#         timeout=30,
#     )
# 
#     response.raise_for_status()
# 
#     new_data = response.json()
#     new_items = new_data.get("data", [])
# 
#     filename = Path(f"{endpoint}.json")
# 
#     try:
#         with open(filename, "r", encoding="utf-8") as file:
#             saved_response = json.load(file)
# 
#     except FileNotFoundError:
#         saved_response = {
#             "pagination_history": [],
#             "data": [],
#         }
# 
#     saved_response["pagination_history"].append(new_data.get("pagination", {}))
#     saved_response["data"].extend(new_items)
# 
#     with open(filename, "w", encoding="utf-8") as file:
#         json.dump(saved_response, file, indent=4, ensure_ascii=False)
# 
#     print(f" {len(new_items)} new records added to {filename}")
