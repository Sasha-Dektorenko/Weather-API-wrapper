from ..clients.weather_client import WeatherClient, get_weather_client
from fastapi import Depends
from ..schemas import DailyWeather, CurrentWeather, WeeklyWeather
from ..clients.redis_client import get_redis_client
import redis.asyncio as redis
from ..core.config import settings
import json
from loguru import logger

def get_weather_service(weather_client: WeatherClient = Depends(get_weather_client), 
                        redis_client: redis.Redis = Depends(get_redis_client)) -> "WeatherService":
    return WeatherService(weather_client=weather_client, redis_client=redis_client)

class WeatherService:
    def __init__(self, weather_client: WeatherClient = Depends(get_weather_client), redis_client: redis.Redis = Depends(get_redis_client)):
        self.weather_client = weather_client
        self.redis_client = redis_client
    
        
    async def get_current_weather(self, city: str) -> CurrentWeather:
        city_key = f"weather:{city.lower()}"
        raw_key = f"weather:raw_full:{city.lower()}"
        
        cached_data = await self.redis_client.get(city_key)
        if cached_data:
            logger.info(f"Current weather for {city} served from fast cache")
            weather = CurrentWeather.model_validate_json(cached_data)
            weather.source = "cache"
            return weather

        source = "api"
        first_day = {}
        current_conditions = {}

        raw_data_json = await self.redis_client.get(raw_key)
        if raw_data_json:
            logger.info(f"Current weather for {city} served from deep raw cache")
            raw_data = json.loads(raw_data_json)
            city_name = raw_data.get("address", city)
            current_conditions = raw_data.get("currentConditions", {})
            first_day = raw_data.get("days", [{}])[0]
            source = "cache (raw)"
        else:
            logger.info(f"Fetching current weather for {city} from external API")
            weather_data = await self.weather_client.get_weather(city)
            city_name = weather_data.get("address", city)
            current_conditions = weather_data.get("currentConditions", {})
            days = weather_data.get("days", [{}])
            first_day = days[0] if days else {}
        
        data_to_return = CurrentWeather.model_validate({
            **current_conditions,
            "city": city_name,
            "description": first_day.get("description", ""),
            "hourly": first_day.get("hours", []),
            "source": source
        })
        
        await self.redis_client.setex(
            city_key, 
            settings.short_cache_expiration,
            value=data_to_return.model_dump_json()
        )
        
        return data_to_return
        
    async def get_weather_by_date(self, city: str, date: str) -> DailyWeather:
        raw_key = f"weather:raw_full:{city.lower()}"
        model_key = f"weather:daily:{city.lower()}:{date}" 
        
        cached_model_json = await self.redis_client.get(model_key)
        if cached_model_json:
            daily_weather = DailyWeather.model_validate_json(cached_model_json)
            daily_weather.source = "cache (model)"
            return daily_weather

        daily_data = None
        city_name = city
        source = "api"
        
        raw_data_json = await self.redis_client.get(raw_key)
        if raw_data_json:
            raw_data = json.loads(raw_data_json)
            city_name = raw_data.get("address", city)
            
            daily_data = next((d for d in raw_data.get("days", []) if d.get("datetime") == date), None)
            
            if daily_data:
                source = "cache (raw)"

        if not daily_data:
            weather_data = await self.weather_client.get_weather(city, date)
            city_name = weather_data.get("address", city)
            days = weather_data.get("days", [])
            if not days:
                from ..core.exceptions import ResourceNotFoundException
                raise ResourceNotFoundException(f"No daily data found for {date}")
            daily_data = days[0] 
            
            
        weather_payload = {
            **daily_data,
            "city": city_name,
            "hourly": daily_data.get("hours", []), 
            "source": source
        }
        
        data_to_return = DailyWeather.model_validate(weather_payload)
        
        
        await self.redis_client.setex(
            model_key, 
            settings.short_cache_expiration, 
            value=data_to_return.model_dump_json()
        )
        
        return data_to_return
    
    async def get_week_forecast(self, city: str, days: int = 15) -> WeeklyWeather:
            city_key = f"weather:weekly:{city.lower()}:{days}"
            raw_key = f"weather:raw_full:{city.lower()}"
            
        
            cached_model_json = await self.redis_client.get(city_key)
            if cached_model_json:
                logger.info(f"Forecast for {city} ({days} days) served from fast cache")
                weekly_weather = WeeklyWeather.model_validate_json(cached_model_json)
                weekly_weather.source = "cache (model)"
                return weekly_weather
                
            raw_data_json = await self.redis_client.get(raw_key)
            source = "api"
            
            if raw_data_json:
                logger.info(f"Forecast for {city} served from deep raw cache")
                raw_data = json.loads(raw_data_json)
                city_name = raw_data.get("address", city)
                days_data = raw_data.get("days", [])[:days]
                source = "cache (raw)"
            else:
                logger.info(f"Fetching forecast for {city} from external API")
                weather_data = await self.weather_client.get_weather(city)
                city_name = weather_data.get("address", city)
                days_data = weather_data.get("days", [])
                
                await self.redis_client.setex(
                    raw_key,
                    settings.long_cache_expiration,
                    value=json.dumps(weather_data)
                )
                days_data = days_data[:days]
                
            weather_payload = {
                "city": city_name,
                "days": days_data,
                "source": source
            }
            
            data_to_return = WeeklyWeather.model_validate(weather_payload)
            
            await self.redis_client.setex(
                city_key,
                settings.short_cache_expiration,
                value=data_to_return.model_dump_json()
            )
            
            return data_to_return