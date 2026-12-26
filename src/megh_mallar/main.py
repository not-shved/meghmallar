from typing import Any

import argparse
import requests
import subprocess



def get_api():
    with open("keys/openweather.txt", 'r') as file:
        API_KEY = file.readline().strip()
        return API_KEY


def greet_user():
    print("Welcome to Megh-Mallar")
    print("A CLImate Application")


def get_city():
    city = input("Enter City name: ")
    
    return city


def fetch_weather(city, api_key):
    
    URL = "https://api.openweathermap.org/data/2.5/weather"
    
    response = requests.get(
        URL,
        params={
            "q": city,
            "appid": api_key,
            "units": "metric"
            },
        timeout=10
    )

    if response.status_code == 200:
        return response.json()
    
    return None


def show_weather(city, weather):
    print("Weather for", city.title())
    print("Weather: ", weather["weather"][0]["main"])
    print("Temperature: ", weather["main"]["temp"], "°C")
    print("Pressure: ", weather["main"]["pressure"], "hPa")
    

def show_weather_oneline(city, weather):
    print(f"{city.title()} | {weather["weather"][0]["main"]} | {weather["main"]["temp"]}°C | {weather["main"]["pressure"]} hPa")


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
    args = parser.parse_args()
    
    greet_user()
    
    city = (args.city or get_city()).strip()
    api_key = get_api()
    weather_data = fetch_weather(city, api_key)
    
    subprocess.run("clear", shell=True)
    if args.oneline:
        show_weather_oneline(city, weather_data)
    else:
        show_weather(city, weather_data)



if __name__ == "__main__":
    main()