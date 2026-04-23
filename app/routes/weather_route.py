from fastapi import APIRouter, Depends
from app.schemas.weather_schemas import currentWeather
from ..services import WeatherService, get_weather_service


weather_router = APIRouter(
    prefix="/api/weather",
    tags=["Weather"],
)

@weather_router.get("/{city}", response_model=currentWeather)
async def get_weather(city: str, weather_service: WeatherService = Depends(get_weather_service)):
    return await weather_service.get_current_weather(city)