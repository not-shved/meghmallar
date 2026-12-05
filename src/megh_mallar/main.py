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
    URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    response = requests.get(url=URL)

    if response.status_code == 200:
        return response.json()
    
    return None


def show_weather(city, weather):
    print("Weather for", city.title())
    print("Weather: ", weather["weather"][0]["main"])
    print("Temperature: ", weather["main"]["temp"], "°C")
    print("Pressure: ", weather["main"]["pressure"], "hPa")


def main():
    greet_user()
    
    city = get_city()
    api_key = get_api()
    weather_data = fetch_weather(city, api_key)
    
    subprocess.run("clear", shell=True)
    show_weather(city, weather_data)



if __name__ == "__main__":
    main()