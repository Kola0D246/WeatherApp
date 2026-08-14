from dotenv import load_dotenv
import requests
import os

load_dotenv()

def get_weather_data(city="Indore"):
    request_url = f'http://api.openweathermap.org/data/2.5/weather?appid={os.getenv("APIKEY")}&q={city}&units=metric'

    weather_data = requests.get(request_url).json()      # give json data
    return weather_data