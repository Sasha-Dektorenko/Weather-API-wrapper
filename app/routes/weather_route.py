from fastapi import APIRouter, Depends
from app.schemas.weather_schemas import DailyWeather, CurrentWeather, WeeklyWeather
from ..services import WeatherService, get_weather_service


weather_router = APIRouter(
    prefix="/api/weather",
    tags=["Weather"],
)

@weather_router.get("/forecast/{city}", response_model=WeeklyWeather)
async def get_weekly_forecast(city: str, weather_service: WeatherService = Depends(get_weather_service)):
    return await weather_service.get_week_forecast(city)

@weather_router.get("/{city}/{date}", response_model=DailyWeather)
async def get_weather_by_date(city: str, date: str, weather_service: WeatherService = Depends(get_weather_service)):
    return await weather_service.get_weather_by_date(city, date)

@weather_router.get("/{city}" , response_model=CurrentWeather)
async def get_weather(city: str, weather_service: WeatherService = Depends(get_weather_service)):
    return await weather_service.get_current_weather(city)