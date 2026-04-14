import pandas as pd

def transform_data(data):
    return pd.DataFrame([{
        "city": data['name'],
        "temperature": data['main']['temp'],
        "humidity": data['main']['humidity'],
        "weather": data['weather'][0]['description']
        }])
