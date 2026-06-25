from bs4 import BeautifulSoup
from selenium.webdriver.common.devtools.v147.fetch import continue_request

table_item_s = {"items": []}

soup = BeautifulSoup("<html><td> <td></html>", "html.parser")

rows = soup.find_all("tr")

for row in rows:
    cells = row.find_all("td", recursive=False)

    if len(cells) < 2:
        continue
    production_names = {
        "P1": "Production 1",
    }
    # Example, cells[0] could be id
    table_item = {"first_key": production_names.get(cells[1].get_text(strip=True), ""),}

    if table_item not in table_item_s["items"]:
        table_item_s["items"].append(table_item)

print(len(table_item_s["items"]))
