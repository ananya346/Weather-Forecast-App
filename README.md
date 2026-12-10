# Weather Forecast App 🌦️

A real-time weather forecasting web application built using Python, Flask, and the OpenWeather API.

## Features

- Real-time weather information for cities worldwide.
- 5-day weather forecast.
- Current temperature and feels-like temperature.
- Humidity, wind speed, and wind direction.
- Sunrise and sunset timings.
- Atmospheric pressure and visibility.
- Dynamic weather-based backgrounds.
- Search history using browser local storage.
- Current location detection using browser geolocation.
- Error handling for invalid city names and network issues.
- Responsive user interface.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- OpenWeather API

## Project Structure

```text
Weather-Forecast-App/
│
├── app.py
├── .gitignore
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## Installation and Setup

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Weather-Forecast-App
```

3. Install the required packages:

```bash
pip install flask requests python-dotenv
```

4. Create a `.env` file in the project folder and add your OpenWeather API key:

```text
WEATHER_API_KEY=your_api_key_here
```

5. Run the application:

```bash
python app.py
```

6. Open your browser and visit:

```text
http://127.0.0.1:5000/
```

##API

Weather data is provided by the [OpenWeather API](https://openweathermap.org/api).

## Author

Ananya Mewara
