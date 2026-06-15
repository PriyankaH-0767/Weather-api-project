


import requests

# Replace with your WeatherAPI key
API_KEY = "ADD key"

# To store search history
search_history = []

while True:
    city = input("\nEnter city name: ")

    try:
        url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

        response = requests.get(url)

        data = response.json()

        # Invalid city check
        if "error" in data:
            print("City not found. Please enter a valid city name.")

        else:
            # Add city to history
            search_history.append(data["location"]["name"])

            temp = data["current"]["temp_c"]
            feels_like = data["current"]["feelslike_c"]
            condition = data["current"]["condition"]["text"]

            print("\n========== WEATHER REPORT ==========\n")

            print("City           :", data["location"]["name"])
            print("Region         :", data["location"]["region"])
            print("Country        :", data["location"]["country"])

            print("\nTemperature    :", temp, "°C")
            print("Feels Like     :", feels_like, "°C")
            print("Condition      :", condition)
            print("Humidity       :", data["current"]["humidity"], "%")
            print("Wind Speed     :", data["current"]["wind_kph"], "km/h")
            print("Last Updated   :", data["current"]["last_updated"])

            # Weather Suggestion
            if "Rain" in condition:
                suggestion = "Carry an umbrella."
            elif "Sunny" in condition or "Clear" in condition:
                suggestion = "Stay hydrated and wear sunscreen."
            elif "Cloud" in condition or "Overcast" in condition:
                suggestion = "Pleasant weather for outdoor activities."
            elif "Mist" in condition or "Fog" in condition:
                suggestion = "Drive carefully due to reduced visibility."
            elif "Snow" in condition:
                suggestion = "Wear warm clothes and travel cautiously."
            else:
                suggestion = "Enjoy your day and stay safe."

            # Comfort / Heat Alert Message
            if feels_like > 38:
                message = "Avoid prolonged exposure to the sun."
            elif feels_like >= 30:
                message = "Warm conditions. Stay hydrated."
            elif feels_like >= 20:
                message = "The temperature is comfortable."
            else:
                message = "Cool weather. Consider carrying a jacket."

            print("\nSuggestion     :", suggestion)
            print("Heat Alert     :", message)

            print("\n====================================")

    except Exception as e:
        print("Something went wrong.")
        print("Error:", e)

    choice = input("\nDo you want to search another city? (yes/no): ").lower()

    if choice != "yes":
        print("\nThank you for using Weather App!")

        # Display Search History
        if search_history:
            print("\n========== SEARCH HISTORY ==========")

            for i, city_name in enumerate(search_history, start=1):
                print(f"{i}. {city_name}")

            print("====================================")

        break