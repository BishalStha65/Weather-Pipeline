from weather.weather_api import fetch_weather
from weather.convert_data import transform_data



data = fetch_weather()

if data:
    df= transform_data(data)
    print(df)
