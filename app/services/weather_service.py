import requests
from datetime import datetime
from app.config import Config

def get_weather_data(city, state, country):
    # Step 1: Get latitude and longitude
    geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city},{state},{country}&limit=1&appid={Config.API_KEY}"
    geo_resp = requests.get(geo_url).json()

    # Check if location was found
    if not isinstance(geo_resp, list) or len(geo_resp) == 0:
        return {
            "city": city,
            "temperature": "N/A",
            "main": "N/A",
            "description": "Location not found",
            "icon": "01d"
        }

    lat = geo_resp[0].get('lat')
    lon = geo_resp[0].get('lon')

    if lat is None or lon is None:
        return {
            "city": city,
            "temperature": "N/A",
            "main": "N/A",
            "description": "Coordinates not found",
            "icon": "01d"
        }

    # Step 2: Get current weather
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={Config.API_KEY}&units=metric"
    weather_resp = requests.get(weather_url).json()

    if 'main' not in weather_resp or 'weather' not in weather_resp:
        return {
            "city": city,
            "temperature": "N/A",
            "main": "N/A",
            "description": "Weather data not available",
            "icon": "01d"
        }

    # Step 3: Get forecast data
    forecast = get_forecast_data(lat, lon)

    # Final response
    return {
        "city": city,
        "temperature": weather_resp['main']['temp'],
        "main": weather_resp['weather'][0]['main'],
        "description": weather_resp['weather'][0]['description'],
        "icon": weather_resp['weather'][0]['icon'],
        "forecast": forecast
    }

def get_forecast_data(lat, lon):
    forecast_url = f"https://api.openweathermap.org/data/3.0/onecall?lat={lat}&lon={lon}&exclude=minutely&appid={Config.API_KEY}&units=metric"
    forecast_resp = requests.get(forecast_url).json()

    hourly = forecast_resp.get("hourly", [])[:6]  # next 6 hours
    daily = forecast_resp.get("daily", [])[:7]    # next 7 days

    return {
        "hourly": [
            {
                "time": datetime.fromtimestamp(h["dt"]).strftime("%I %p"),
                "temp": h["temp"],
                "icon": h["weather"][0]["icon"]
            } for h in hourly
        ],
        "daily": [
            {
                "day": datetime.fromtimestamp(d["dt"]).strftime("%A"),
                "temp": d["temp"]["day"],
                "icon": d["weather"][0]["icon"]
            } for d in daily
        ]
    }
