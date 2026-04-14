import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
CITY = "Kathmandu"

url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

def fetch_weather():
    response = requests.get(url)
    data =response.json()

    if response.status_code != 200:
        print(f"API ERROR:", data)
        return None
    
    return data
