import requests

city = input("Enter city name: ")
api_key = "0abe68f7999a8929542bab91b9632c2a"

url = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": city,
    "appid": api_key,
    "units": "metric"
}

response = requests.get(url, params=params)
data = response.json()

if response.status_code == 200:
    weather = data["weather"][0]["description"]
    temp = data["main"]["temp"]

    print("Weather:", weather)
    print("Temperature:", temp, "°C")
else:
    print("Error:", data["message"])