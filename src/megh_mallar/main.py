from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any

import argparse
import os
import requests
import sys



def get_api() -> str | None:
    env_key = os.getenv("OPENWEATHER_API_KEY", "").strip()
    if env_key:
        return env_key
    
    key_file = Path("keys/openweather.txt")
    if key_file.is_file():
        key = key_file.read_text(encoding="utf-8").strip()
        if key:
            return key
    
    print("Please set the 'OPENWEATHER_API_KEY' variable manually, or add your API key into 'keys/openweather.txt'.", file=sys.stderr)


def greet_user():
    print("Welcome to Megh-Mallar")
    print("A CLImate Application")


def get_city():
    city = input("Enter City name: ")
    
    return city


def _handle_http_errors(status, city):
    if status == 401:
        message = "Error 401: Invalid API Key."
    elif status == 404:
        message = f"Error 404: City => {city} could not be found."
    else:
        message = f"Error {status}: Weather could not be fetched."
    
    print(f"\n{message}", file=sys.stderr)


def fetch_weather(city, api_key):
    
    URL = "https://api.openweathermap.org/data/2.5/weather"
    
    try:
        response = requests.get(
            URL,
            params={
                "q": city,
                "appid": api_key,
                "units": "metric"
                },
            timeout=10
        )
    except requests.RequestException as exc:
        print(f"Error: Network Failure [{exc}]", file=sys.stderr)
        return None

    if response.status_code != 200:
        _handle_http_errors(response.status_code, city)
        print("Please rerun the program!")
        return None
    
    return response.json()


def clear_screen(oneline: bool):
    if not oneline and sys.stdout.isatty():
        print("\033[2J\033[H", end="", flush=True)


def show_weather(city, weather):
    print("Weather for", city.title())
    print("Weather: ", weather["weather"][0]["main"])
    print("Temperature: ", weather["main"]["temp"], "°C")
    print("Pressure: ", weather["main"]["pressure"], "hPa")
    print("Feels like: ", weather["main"]["feels_like"], "°C")
    print("Humidity: ", weather["main"]["humidity"], "%")
    print("Wind Speed: ", weather["wind"]["speed"], "m/s")
    

def show_weather_oneline(city, weather):
    print(f"{city.title()} | {weather["weather"][0]["main"]} | {weather["main"]["temp"]}°C | {weather["main"]["pressure"]} hPa | {weather["wind"]["speed"]} m/s")


def main():
    parser = argparse.ArgumentParser(description="Print Weather Info in One Line.")
    parser.add_argument(
        "-o", "--oneline",
        action="store_true",
        help="Use it to enable one line weather disclose"
    )
    parser.add_argument(
        "city",
        nargs="?",
        help="Prompted if City is not Given"
    )
    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"{__version__} is currently installed for megh-mallar",
    )
    args = parser.parse_args()
    
    greet_user()
    
    city = (args.city or get_city()).strip()
    if not city:
        print("Error: Empty name was given for City.", file=sys.stderr)
        return 2
    api_key = get_api()
    if api_key is None:
        return 1
    weather_data = fetch_weather(city, api_key)
    if weather_data is None:
        return 1
    
    clear_screen(args.oneline)
    
    if args.oneline:
        show_weather_oneline(city, weather_data)
    else:
        show_weather(city, weather_data)
        
    return 0

try:
    __version__ = version("megh-mallar")
except PackageNotFoundError:
    __version__ = "unknown"


if __name__ == "__main__":
    main()