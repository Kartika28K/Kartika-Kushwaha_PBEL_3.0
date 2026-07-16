import requests

def get_weather(city):
    try:
        # Step 1: Geocoding
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo = requests.get(
            geo_url,
            params={
                "name": city,
                "count": 1
            }
        ).json()

        if "results" not in geo:
            return None

        lat = geo["results"][0]["latitude"]
        lon = geo["results"][0]["longitude"]

        # Step 2: Current Weather
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather = requests.get(
            weather_url,
            params={
                "latitude": lat,
                "longitude": lon,
                "current": [
                    "temperature_2m",
                    "relative_humidity_2m",
                    "surface_pressure",
                    "wind_speed_10m"
                ]
            }
        ).json()

        current = weather["current"]

        return {
            "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"],
            "pressure": current["surface_pressure"],
            "windspeed": current["wind_speed_10m"]
        }

    except Exception:
        return None