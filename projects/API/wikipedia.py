import requests

"""
Commented version response is summary
Uncommented is extended content
"""


END_POINT = "https://en.wikipedia.org/w/api.php"
HEADERS = {
    "User-Agent":
        "User/0.1 (e-mail)"
}

# #params = {
# #    "action": "query",
# #    "list": "search",
# #    "srsearch": "Airbus A350",
# #    "srlimit": 10,
# #    "format": "json",
# #    "formatversion": 2,
# #}
#params = {
#    "action": "parse",
#    #"prop": "extracts",
#    "page": "Airbus A350",
#    #"exintro": True,
#    #"explaintext": True,
#    "redirects": True,
#    "format": "json",
#    "formatversion": 2,
#}
params = {
    "action": "parse",
    "page": "earth",
    "redirects": True,
    "format": "json",
    "formatversion": 2,
}
response = requests.get(END_POINT,params=params,headers=HEADERS,timeout=30,)
response.raise_for_status()

data = response.json()


# #for result in data["query"]["search"]:
# #    print(result["title"])

# #pages = data["query"]["pages"]
# #page = pages[0]
# #
# #if not pages:
# #    raise RuntimeError("No page returned")
# #if page.get("missing"):
# #    print("Article was not found")
# #else:
# #    print(page["title"])
# #    print(page.get("extract", ""))
