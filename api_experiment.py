import requests
import sys

def get_location_data():
    apiUrl = "https://geocoding-api.open-meteo.com/v1/search?name=Kathmandu&count=1&language=en&format=json"
    response = requests.get(apiUrl)
    response_json = response.json()
    
    if response.status_code != 200:
        return None
    
    else:
        return response_json

def info():
    location_data = get_location_data()

    if location_data is None:
        return None
    if "results" not in location_data or len(location_data["results"]) == 0:
        return None
    
    else:  
        print(location_data)
        location_name = location_data["results"][0]["name"]
        location_latitude = location_data["results"][0]["latitude"]
        location_longitude = location_data["results"][0]["longitude"]
        print(location_name)
        print(location_latitude)
        print(location_longitude)
        
        return location_name, location_latitude, location_longitude

result = info()

if result is None:
    sys.exit("No location data found.")
else:
    location_name, latitude, longitude = result

weatherapiUrl = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,weather_code"
weather_response = requests.get(weatherapiUrl)

if weather_response.status_code == 200:
    weather_data = weather_response.json()
    print(weather_data)
    print("Current Temperature:", weather_data["current"]["temperature_2m"])
    print("Weather Code:", weather_data["current"]["weather_code"])