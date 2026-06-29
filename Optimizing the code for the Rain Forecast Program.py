import json
import os


class WeatherForecast:
    def __init__(self, filename="weather_data.json"):
        self.filename = filename

        if os.path.exists(filename):
            with open(filename, "r") as file:
                self.data = json.load(file)
        else:
            self.data = {}

    def __setitem__(self, date, weather):
        self.data[date] = weather
        with open(self.filename, "w") as file:
            json.dump(self.data, file, indent=4)

    def __getitem__(self, date):
        return self.data.get(date)

    def __iter__(self):
        return iter(self.data)

    def items(self):
        for date, weather in self.data.items():
            yield date, weather


weather_forecast = WeatherForecast()

weather_forecast["2024-07-01"] = "Sunny"
weather_forecast["2024-07-02"] = "Rain"
weather_forecast["2024-07-03"] = "Cloudy"

print(weather_forecast["2024-07-02"])

for date in weather_forecast:
    print(date)

for date, weather in weather_forecast.items():
    print(date, weather)