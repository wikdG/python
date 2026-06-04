"""OpenWeather API"""

import os
import requests
import json
import datetime as dt


weekday = dt.datetime.now().isoweekday()  

forecast_endpoint = "https://api.openweathermap.org/data/2.5/forecast"
daily_endpoint = "https://api.openweathermap.org/data/2.5/weather"

API_KEY = os.getenv('API_KEY')

params = {
    "lat": 15.9654,
    "lon": 103.4270,
    "units": "metric",
    "appid": API_KEY,
}


def semi_weekly_weather():
    if weekday == 1 or weekday == 4:
        fc_response = requests.get(forecast_endpoint, params=params, timeout=30)
        fc_response.raise_for_status()
        weather_data = fc_response.json()
        new_weather = weather_data.get("list", [])

        with open("data.json", "w", encoding="utf-8") as file:
            json.dump(new_weather, file, indent=4, ensure_ascii=False)

def daily_weather():
    daily_response = requests.get(daily_endpoint, params=params, timeout=30)
    daily_response.raise_for_status()
    day_weather = daily_response.json()

    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(day_weather, file, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    semi_weekly_weather()
    daily_weather()