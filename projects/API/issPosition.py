import requests
from datetime import datetime
import smtplib
import time

myEmail = ""
myPassword = ""

myLat = 15.9654
myLong = 103.4270


def isIssOverhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()
    issLatitude = float(data["iss_position"]["latitude"])
    issLongitude = float(data["iss_position"]["longitude"])

    if myLat - 5 <= issLatitude <= myLat + 5 and myLong - 5 <= issLongitude <= myLong + 5:
        return True


def isNight():
    parameters = {
        "lat": myLat,
        "lng": myLong,
        "formatted": 0
    }
    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])
    timeNow = datetime.now().hour

    if timeNow >= sunset or timeNow <= sunrise:
        return True


while True:
    time.sleep(60)
    if isIssOverhead() and isNight():
        connection = smtplib.SMTP("smtp.gmail.com", 587)
        connection.starttls()
        connection.login(myEmail, myPassword)
        connection.sendmail(
            from_addr=myEmail,
            to_addrs=myEmail,
            msg="Subject:Look up 👆🏽\n\n🚀"
        )
