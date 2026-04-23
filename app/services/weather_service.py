from ..clients.weather_client import WeatherClient, get_weather_client
from fastapi import Depends
from ..schemas import currentWeather

def get_weather_service(client: WeatherClient = Depends(get_weather_client)) -> "WeatherService":
    return WeatherService(client=client)

class WeatherService:
    def __init__(self, client: WeatherClient = Depends(get_weather_client)):
        self.client = client
        
    async def get_current_weather(self, city: str):
        weather_data = await self.client.get_weather(city)
        currentConditions = weather_data.get("currentConditions", {})
        present_day = weather_data.get("days", [{}])[0]
        return currentWeather.model_validate({
            "city": weather_data.get("address"),
            "datetime": currentConditions.get("datetime"),
            "temperature": currentConditions.get("temp"),
            "feelslike": currentConditions.get("feelslike"),
            "humidity": currentConditions.get("humidity"),
            "windspeed": currentConditions.get("windspeed"),
            "sunrise": currentConditions.get("sunrise"),
            "sunset": currentConditions.get("sunset"),
            "conditions": currentConditions.get("conditions"),
            "description": present_day.get("description"),
            "icon": currentConditions.get("icon"),
            "source": "api"
        }
        )
        