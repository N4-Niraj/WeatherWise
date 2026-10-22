import requests

def main():
    location = input("Enter a city name(Country Optional): ")
    
    try:
        location_data = search_location(location)
    except requests.RequestException as e:
        print(f"An error occurred while searching for the location: {e}")
        return
    
    if location_data is None:
        print("Location not found. Please check the spelling or try a different location.")
        return
    
    
    print("Select Temperature Unit:")
    print("1. Celsius")
    print("2. Fahrenheit")
    unit_choice = input("Enter your choice (1 or 2): ").strip()
    returned_unit = input_validation(unit_choice)
    
    try:
        weather_data = get_weather(location_data["latitude"], location_data["longitude"], returned_unit)
    except requests.RequestException as e:
        print(f"An error occurred while fetching weather data: {e}")
        return
    
    unit_symbol = "°C" if returned_unit == "celsius" else "°F"
    current = weather_data["current"]
    
    print(f"\nWeather Information for {location_data['name']}, {location_data.get('country', 'Unknown Country')}:")  
    print(f"Temperature: {current['temperature_2m']}{unit_symbol}")
    print(f"Relative Humidity: {current['relative_humidity_2m']}%")
    print(f"Feels Like: {current['apparent_temperature']}{unit_symbol}")
    print(f"Wind Speed: {current['wind_speed_10m']} km/h")
    print(f"Precipitation: {current['precipitation']} mm")
    print(f"Day/Night: {'Day' if current['is_day'] == 1 else 'Night'}")
    
    current_weather_code = current['weather_code']
    weather_description = get_weather_description(current_weather_code)
    print(f"Weather Condition: {weather_description}")
    
    
    try:
        daily_forecast_data = daily_forecast(weather_data["daily"])
        
    except KeyError:
        print("Daily forecast data is not available.")
        return
    
    print("\nFour-Day Forecast")
    print("-------------------")
    print(f"Date       | Weather Condition | High Temp | Low Temp | Precipitation")
    print("---------------------------------------------------------------")
    for day in daily_forecast_data:
        print(
            f"{day['date']} | {day['weather_description']} | "
            f"High: {day['max_temp']}{unit_symbol} | "
            f"Low: {day['min_temp']}{unit_symbol} | "
            f"Precipitation: {day['precipitation']} mm"
        )
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    

def get_weather_description(weather_code):
    weather_descriptions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        66: "Light freezing rain",
        67: "Heavy freezing rain",
        71: "Slight snow fall",
        73: "Moderate snow fall",
        75: "Heavy snow fall",
        77: "Snow grains",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        85: "Slight snow showers",
        86: "Heavy snow showers",
        95: "Thunderstorm (slight or moderate)",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }
    
    return weather_descriptions.get(weather_code, "Unknown weather condition")
    
def input_validation(unit_choice):
    
    while unit_choice not in ['1', '2']:
        print("Invalid choice. Please try again.")
        unit_choice = input("Enter your choice (1 or 2): ").strip()
    if unit_choice == '1':
        unit = 'celsius'
    elif unit_choice == '2':    
        unit = 'fahrenheit'

    return unit
            
def search_location(location):
    if not location.strip():
        return None
        
    params = {
        "name": location,
        "count": 10,
        "language": "en",
        "format": "json"
    }
    
    apiUrl = f"https://geocoding-api.open-meteo.com/v1/search"
    response = requests.get(apiUrl, params=params, timeout=10) 
    response.raise_for_status()
    
    json_data = response.json()
    locations = json_data.get("results", [])
    
    if len(locations) == 0:
        return None
    elif len(locations) == 1:
        return locations[0]
    else:
        
        for number, location in enumerate(locations, start=1):
            print(f"{number}. {location['name']}, {location.get('country', 'Unknown Country')},  {location.get('admin1', 'None')}")  
        choice = input("Enter the number corresponding to your location: ")
        while not choice.isdigit() or int(choice) < 1 or int(choice) > len(locations):
            print("Invalid choice. Please try again.")
            choice = input("Enter the number corresponding to your location: ")
        selected_location = locations[int(choice) - 1]
        
        return selected_location    

def get_weather(latitude, longitude, unit):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,wind_speed_10m",
        "temperature_unit": unit,
        "timezone": "auto",
        "forecast_days": 4,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,weather_code"
    }
    
    weatherapiUrl = f"https://api.open-meteo.com/v1/forecast"
    response = requests.get(weatherapiUrl, params=params, timeout=10)
    response.raise_for_status()
    weather_data = response.json()
    
    return weather_data
     
def daily_forecast(daily_data):
    forecast = []

    for i in range(len(daily_data["time"])):
        date = daily_data["time"][i]
        max_temp = daily_data["temperature_2m_max"][i]
        min_temp = daily_data["temperature_2m_min"][i]
        precipitation = daily_data["precipitation_sum"][i]
        weather_code = daily_data["weather_code"][i]
        weather_description = get_weather_description(weather_code)
        
        forecast.append({
            "date": date,
            "max_temp": max_temp,
            "min_temp": min_temp,
            "precipitation": precipitation,
            "weather_description": weather_description,
            "weather_code": weather_code
        })

    return forecast

if __name__ == "__main__":
    main()