
from flask import Flask, render_template, request
from dotenv import load_dotenv
import os
import requests
from datetime import datetime

load_dotenv() 

API_KEY = os.getenv("WEATHER_API_KEY")

app = Flask(__name__)
@app.template_filter("datetimeformat")
def datetimeformat(value):
    return datetime.fromtimestamp(value).strftime("%I:%M %p")
def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "appid": API_KEY,
        "units": "metric"
    }

    if "," in city:
        latitude, longitude = city.split(",")
        params["lat"] = float(latitude)
        params["lon"] = float(longitude)
    else:
        params["q"] = city

    try:
        response = requests.get(url, params=params, timeout=10)
        return response.json()

    except (requests.exceptions.RequestException, ValueError):
        return {
            "cod": "error",
            "message": "Unable to fetch weather. Please try again."
        }

    
def get_forecast(city):
    url = "https://api.openweathermap.org/data/2.5/forecast"

    params = {
        "appid": API_KEY,
        "units": "metric"
    }

    if "," in city:
        latitude, longitude = city.split(",")
        params["lat"] = float(latitude)
        params["lon"] = float(longitude)
    else:
        params["q"] = city

    try:
        response = requests.get(url, params=params, timeout=10)
        return response.json()

    except (requests.exceptions.RequestException, ValueError):
        return {
            "cod": "error",
            "message": "Unable to fetch forecast data."
        }

    



@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    forecast = None
    error = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()

        if not city:
            error = "Please enter a city name."

        else:
            data = get_weather(city)

            if data.get("cod") == 200:
                weather = data

                forecast_data = get_forecast(city)

                if forecast_data.get("cod") == "200":
                    forecast = [
                        item for item in forecast_data["list"]
                        if "12:00:00" in item["dt_txt"]
                    ]
                else:
                    error = "Unable to fetch the 5-day forecast."

            else:
                error = data.get("message", "Unable to fetch weather.")

    return render_template(
        "index.html",
        weather=weather,
        forecast=forecast,
        error=error
    )



if __name__ == "__main__":
    app.run(debug=True)

  

