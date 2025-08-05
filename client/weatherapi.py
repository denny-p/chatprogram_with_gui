import requests

class WeatherAPI:

    def __init__(self):
        pass

    @staticmethod
    def get_forecast(lat: str = "51.34", long: str = "12.37"):

        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&current_weather=true"

        response = requests.get(url)

        if response.status_code == 200:

            data = response.json()
            weather = data['current_weather']

            return f'$Aktuelle Temperatur > {weather['temperature']} °C\nAktuelle Windgeschwindigkeit > {weather['windspeed']} km/h\n'

        else:
            return "$API not responding"





