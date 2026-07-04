import requests
import json

city = input("Enter city name: ")

url = f"https://wttr.in/{city}?format=j1"

try:
    response = requests.get(url)
    data = response.json()

    with open("weather_data.json", "w") as file:
        json.dump(data, file, indent=4)

    temperature = data["current_condition"][0]["temp_C"]
    humidity = data["current_condition"][0]["humidity"]
    weather = data["current_condition"][0]["weatherDesc"][0]["value"]

    report = f"""
Weather Report
--------------
City: {city}
Temperature: {temperature} °C
Humidity: {humidity} %
Condition: {weather}
"""

    with open("report.txt", "w") as file:
        file.write(report)

    print(report)
    print("Report Generated Successfully!")

except Exception as e:
    print("Error:", e)