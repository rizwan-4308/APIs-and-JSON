# Weather App

import requests

# API CONFIGURATION
API_KEY = "9756544b99b75d8e2db9330faf3ecf94"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

# This URL looks like:
# https://api.openweathermap.org/data/2.5/weather?q=London&appid=a1b2c3d4...&units=metric

    print("------------------------------------------")
    print(f"🔍 Searching weather for {city}...")

    # Step 4: Send the request
    response = requests.get(url)

    # Step 5: Check if they answered
    if response.status_code == 200:
        # success
        data = response.json()
        return data
    else:
        return None


def display_weather(weather):

    if not weather:
        print("❌ City not found. Please check the spelling.")
        return

    # Extract data from JSON

    city = weather['name']
    country = weather['sys']['country']
    temp = weather['main']['temp']
    feels_like = weather['main']['feels_like']
    humidity = weather['main']['humidity']
    pressure = weather['main']['pressure']

    # Weather description
    description = weather['weather'][0]['description']

    # Wind data
    wind_speed = weather['wind']['speed']

    # Display everything nicely
    print("\n" + "=" * 50)
    print(f"📍 Weather in {city}, {country}")
    print("=" * 50)
    print(f"🌡️  Temperature: {temp}°C (feels like {feels_like}°C)")
    print(f"☁️  Condition: {description.title()}")
    print(f"💧 Humidity: {humidity}%")
    print(f"🌬️  Wind Speed: {wind_speed} m/s")
    print(f"🔽 Pressure: {pressure} hPa")
    print("=" * 50 + "\n")

def save_to_json(weather):
    """Save weather data to a JSON file"""
    if not weather:
        return
#
while True:
    city = input("Enter a city name (or Q to exit): ").strip().title()


    if city.lower() == "q":
        print("Goodbye 👋")
        break

    weather = get_weather(city)

    if weather:
        temp = weather["main"]["temp"]
        print(f"--> Temperature in {city}: {temp}°C")
        print("-----------------------------------------------")
    else:
        print("City not found. Please check the spelling and try again.")