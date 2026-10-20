import requests

def main():
    location = input("Enter a city name(Country Optional): ")
    
    location_data = search_location(location)
    
    if location_data is None:
        print("Location not found. Please check the spelling or try a different location.")
        return
    
    print("Select Temperature Unit:")
    print("1. Celsius")
    print("2. Fahrenheit")
    unit_choice = input("Enter your choice (1 or 2): ").strip()
    returned_unit = input_validation(unit_choice)
    
    
def input_validation(unit_choice):
    
    while unit_choice not in ['1', '2']:
        print("Invalid choice. Please try again.")
        unit_choice = input("Enter your choice (1 or 2): ").strip()
    if unit_choice == '1':
        unit = 'C'
    elif unit_choice == '2':    
        unit = 'F'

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
    
    if response.status_code != 200:
        return None
    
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
            
if __name__ == "__main__":
    main()