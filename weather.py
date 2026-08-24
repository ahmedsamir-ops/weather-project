import requests

while True:
    city = input("Enter city name (or 'quit' to exit): ")
    if city.lower() == 'quit':
        break
    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        temp = data['current_condition'][0]['temp_C']
        description = data['current_condition'][0]['weatherDesc'][0]['value']

        print(f"Weather in {city}:")
        print(f"Temperature: {temp}°C")
        print(f"Condition: {description}")

        with open('weather_log.txt', 'a') as log:
            log.write(f"{city}: {temp}°C, {description}\n")

        print("Result saved to weather_log.txt")

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")
    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
    except KeyError:
        print("Error: City not found or invalid.")
    except requests.exceptions.HTTPError:
        print("Error: City not found or invalid.")