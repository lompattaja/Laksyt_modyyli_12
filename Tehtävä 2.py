import json
import requests

kaupunki = input("Anna paikkakunta: ")
api_key = "c22162caac5c68dd1ed677fb888ecced"
pyynto = f"https://api.openweathermap.org/data/2.5/weather?q={kaupunki}&appid={api_key}&units=metric&lang=fi"

try:
    vastaus = requests.get(pyynto)
    if vastaus.status_code == 200:
        json_vastaus = vastaus.json()
        print(json.dumps(json_vastaus, indent=2))
        print("Sää:", json_vastaus["weather"][0]["description"])
        print("Lämpötila:", json_vastaus["main"]["temp"], "°C")
    else:
        print("Virhe haussa:", vastaus.status_code)
except requests.exceptions.RequestException:
    print("Hakua ei voitu suorittaa.")
