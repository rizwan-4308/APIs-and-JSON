# Weather App - Version 4: Favorites

import requests
import json
import os
from datetime import datetime

API_KEY = "9756544b99b75d8e2db9330faf3ecf94"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"
FAVORITES_FILE = "favorites.json"


def load_favorites():
    # Load favorites from JSON file
    if os.path.exists(FAVORITES_FILE):
        with open(FAVORITES_FILE, 'r') as file:
            return json.load(file)
    return []


def save_favorites(favorites):
    # Save favorites to JSON file
    with open(FAVORITES_FILE, 'w') as file:
        json.dump(favorites, file, indent=4)


def add_to_favorites(weather):
    # Add city to favorites
    if not weather:
        return

    favorites = load_favorites()
    city = weather['name']

    # Check if already in favorites
    for fav in favorites:
        if fav['city'].lower() == city.lower():
            print(f"ℹ️  {city} is already in favorites!")
            return

    # Create favorite entry
    favorite = {
        "city": weather['name'],
        "country": weather['sys']['country'],
        "last_temp": weather['main']['temp'],
        "added_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    favorites.append(favorite)
    save_favorites(favorites)
    print(f"⭐ {city} added to favorites!")


def show_favorites():
    """Display all favorites"""
    favorites = load_favorites()

    if not favorites:
        print("📝 No favorites yet!")
        return

    print("\n" + "=" * 50)
    print("⭐ YOUR FAVORITE CITIES")
    print("=" * 50)
    for i, fav in enumerate(favorites, 1):
        print(f"{i}. {fav['city']}, {fav['country']}")
        print(f"   Last recorded: {fav['last_temp']}°C")
        print(f"   Added: {fav['added_at']}")
        print()
    print("=" * 50 + "\n")


def get_weather(city):
    """Fetch weather data"""
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    return None


def display_weather(weather):
    """Display weather"""
    if not weather:
        print("❌ City not found.")
        return

    print("\n" + "=" * 50)
    print(f"📍 {weather['name']}, {weather['sys']['country']}")
    print("=" * 50)
    print(f"🌡️  Temperature: {weather['main']['temp']}°C")
    print(f"☁️  Condition: {weather['weather'][0]['description'].title()}")
    print(f"💧 Humidity: {weather['main']['humidity']}%")
    print(f"🌬️  Wind: {weather['wind']['speed']} m/s")
    print("=" * 50 + "\n")


# MAIN MENU
def main_menu():
    """Display main menu"""
    while True:
        print("\n" + "=" * 50)
        print("🌤️  WEATHER APP")
        print("=" * 50)
        print("1. Search weather")
        print("2. View favorites")
        print("3. Quit")
        print("=" * 50)

        choice = input("Choose option (1-3): ").strip()

        if choice == "1":
            city = input("\nEnter city name: ").strip()
            weather = get_weather(city)

            if weather:
                display_weather(weather)

                # Ask to add to favorites
                add = input("⭐ Add to favorites? (y/n): ").lower()
                if add == 'y':
                    add_to_favorites(weather)

        elif choice == "2":
            show_favorites()

        elif choice == "3":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid option!")


# Run the program
if __name__ == "__main__":
    main_menu()