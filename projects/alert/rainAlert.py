import requests

endPoint = "https://api.openweathermap.org/data/2.5/forecast"
apiKey = "94a5c746161a6d9dd596de2c96496ddd"

weatherParams = {
    "lat": 60.1695,
    "lon": 24.9355,
    "appid": apiKey,
}

response = requests.get(endPoint, params=weatherParams)
print(response.json())
