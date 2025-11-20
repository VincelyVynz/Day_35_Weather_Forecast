from api_key import API_KEY, LON, LAT, OWM_ENDPOINT, COUNT

import requests

parameters= {
    "lat": LAT,
    "lon": LON,
    "cnt": COUNT,
    "appid": API_KEY,
}

response = requests.get(url=OWM_ENDPOINT, params=parameters)
response.raise_for_status()
weather_data = response.json()

for hour_data in weather_data["list"]:
    #print(f"Time: {hour_data["dt_txt"]}\nWeather: {hour_data["weather"][0]["main"]} - {hour_data["weather"][0]["description"]}\n")
    print(f"{hour_data["weather"][0]["description"].title()} at {hour_data["dt_txt"]}\n")

#print(weather_data["list"][0]["weather"][0]["main"])