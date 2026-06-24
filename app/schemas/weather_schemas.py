from pydantic import BaseModel, Field

class HourlyWeather(BaseModel):
    time: str = Field(..., description="Time of the weather data in ISO format", alias="datetime")
    temperature: float = Field(..., description="Temperature in Celsius", alias="temp")
    conditions: str = Field(..., description="Weather condition code")
    icon: str = Field(..., description="Which icon to use for the weather condition")
    
    model_config = {
        "from_attributes": True,
        "extra": "ignore",
        "str_strip_whitespace": True,
        "populate_by_name": True
                    }

class CurrentWeather(BaseModel):
    city: str = Field(..., description="City name")
    datetime: str = Field(..., description="Time of the weather data in ISO format")
    temp: float = Field(..., description="Current temperature in Celsius")
    feelslike: float = Field(..., description="Feels like temperature in Celsius")
    humidity: float = Field(..., description="Current humidity percentage")
    windspeed: float = Field(..., description="Current wind speed in km/h")
    sunrise: str = Field(..., description="Sunrise time in ISO format")
    sunset: str = Field(..., description="Sunset time in ISO format")
    visibility: float = Field(..., description="Current visibility in km")
    uvindex: int = Field(..., description="Current UV index")
    conditions: str = Field(..., description="Weather condition code")
    icon: str = Field(..., description="Which icon to use for the weather condition")
    hourly: list[HourlyWeather] = Field(default_factory=list, description="List of hourly weather data")
    source: str = "api"
    
    model_config = {
        "from_attributes": True,
        "extra": "ignore",
        "str_strip_whitespace": True,
        "populate_by_name": True,
        "json_schema_extra": {
            "example": {
                "city": "Kyiv",
                "datetime": "2026-06-24T12:00:00",
                "temp": 25.5,
                "feelslike": 26.0,
                "humidity": 45.0,
                "windspeed": 10.5,
                "sunrise": "2026-06-24T05:00:00",
                "sunset": "2026-06-24T21:00:00",
                "visibility": 10.0,
                "uvindex": 5,
                "conditions": "Clear",
                "icon": "clear-day",
                "hourly": [],
                "source": "api"
            }
        }
    }
    
class DailyWeather(BaseModel):
    city: str = Field(..., description="City name")
    date: str = Field(..., description="Date in YYYY-MM-DD format", alias="datetime")
    tempmax: float = Field(..., description="Highest daily temperature")
    tempmin: float = Field(..., description="Lowest daily temperature")
    temp: float = Field(..., description="Average daily temperature")
    humidity: float = Field(..., description="Average daily humidity percentage")
    windspeed: float = Field(..., description="Average daily wind speed in km/h")
    sunrise: str = Field(..., description="Sunrise time in ISO format")
    sunset: str = Field(..., description="Sunset time in ISO format")
    conditions: str = Field(..., description="Weather condition code")
    icon: str = Field(..., description="Which icon to use for the weather condition")
    hourly: list[HourlyWeather] = Field(default_factory=list, description="List of hourly weather data")
    source: str = "api"

    model_config = {
        "from_attributes": True,
        "populate_by_name": True,
        "extra": "ignore",
        "json_schema_extra": {
            "example": {
                "city": "Kyiv",
                "datetime": "2026-06-24",
                "tempmax": 28.0,
                "tempmin": 18.0,
                "temp": 23.0,
                "humidity": 50.0,
                "windspeed": 12.0,
                "sunrise": "2026-06-24T05:00:00",
                "sunset": "2026-06-24T21:00:00",
                "conditions": "Partially cloudy",
                "icon": "partly-cloudy-day",
                "hourly": [],
                "source": "api"
            }
        }
    }

class ShortDayWeather(BaseModel):
    date: str = Field(..., description="Date in YYYY-MM-DD format", alias="datetime")
    tempmax: float = Field(..., description="Maximum daily temperature", alias="tempmax")
    tempmin: float = Field(..., description="Minimum daily temperature", alias="tempmin")
    conditions: str = Field(..., description="Weather condition code")
    icon: str = Field(..., description="Icon identifier for the condition")

    model_config = {
        "populate_by_name": True,
        "extra": "ignore",
        "str_strip_whitespace": True
    }

class WeeklyWeather(BaseModel):
    city: str = Field(..., description="City name")
    days: list[ShortDayWeather] = Field(default_factory=list, description="List of daily weather data for 15 days")
    source: str = "api"

    model_config = {
        "populate_by_name": True,
        "extra": "ignore",
        "json_schema_extra": {
            "example": {
                "city": "Kyiv",
                "days": [
                    {
                        "datetime": "2026-06-24",
                        "tempmax": 28.0,
                        "tempmin": 18.0,
                        "conditions": "Partially cloudy",
                        "icon": "partly-cloudy-day"
                    }
                ],
                "source": "api"
            }
        }
    }