from app.core.config import settings
from httpx import AsyncClient
from ..core.config import settings

def get_weather_client() -> "WeatherClient":
    return WeatherClient(api_key=settings.weather_api_key, base_url=settings.weather_base_url)

class WeatherClient:
    def __init__(self, api_key: str, base_url: str):
        self.api_key = api_key
        self.base_url = base_url

    async def get_weather(self, location: str, date: str = None) -> dict: #type: ignore 
        params = {
            "unitGroup": "metric",
            "key": self.api_key,
            "contentType": "json",
        }
        
        url_path = f"{location}/{date}" if date else location
        url = f"{self.base_url}{url_path}"
        
        async with AsyncClient() as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()
        
