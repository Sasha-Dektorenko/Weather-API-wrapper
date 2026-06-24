from fastapi import APIRouter, Depends, Request, Query
from app.schemas.weather_schemas import DailyWeather, CurrentWeather, WeeklyWeather
from ..services import WeatherService, get_weather_service
from ..core.rate_limiter import limiter

weather_router = APIRouter(
    prefix="/api/weather",
    tags=["Weather"],
)

@weather_router.get("/forecast/{city}", response_model=WeeklyWeather, summary="Get Weekly Forecast", description="Returns a multi-day weather forecast for the specified city. You can limit the number of days returned using the `days` query parameter (default 15).")
@limiter.limit("5/minute")
async def get_weekly_forecast(request: Request, city: str, days: int = Query(15, ge=1, le=15, description="Number of days to return (1-15)"), weather_service: WeatherService = Depends(get_weather_service)):
    return await weather_service.get_week_forecast(city, days)

@weather_router.get("/{city}/{date}", response_model=DailyWeather, summary="Get Weather by Date", description="Returns weather data for a specific city on a specific date (YYYY-MM-DD).")
@limiter.limit("5/minute")
async def get_weather_by_date(request: Request, city: str, date: str, weather_service: WeatherService = Depends(get_weather_service)):
    return await weather_service.get_weather_by_date(city, date)

@weather_router.get("/{city}", response_model=CurrentWeather, summary="Get Current Weather", description="Returns current weather conditions for the specified city.")
@limiter.limit("5/minute")
async def get_weather(request: Request, city: str, weather_service: WeatherService = Depends(get_weather_service)):
    return await weather_service.get_current_weather(city)