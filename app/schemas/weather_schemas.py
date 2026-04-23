from pydantic import BaseModel, Field

class currentWeather(BaseModel):
    city: str = Field(..., description="City name")
    datetime: str = Field(..., description="Time of the weather data in ISO format")
    temperature: float = Field(..., description="Current temperature in Celsius", alias="temp")
    feelslike: float = Field(..., description="Feels like temperature in Celsius")
    humidity: float = Field(..., description="Current humidity percentage")
    windspeed: float = Field(..., description="Current wind speed in km/h")
    sunrise: str = Field(..., description="Sunrise time in ISO format")
    sunset: str = Field(..., description="Sunset time in ISO format")
    conditions: str = Field(..., description="Weather condition code")
    description: str = Field(..., description="Textual description of the weather condition")
    icon: str = Field(..., description="Which icon to use for the weather condition")
    source: str = Field(..., description="Data source for the weather information")
    
    model_config = {
        "from_attributes": True,
        "extra": "ignore",
        "str_strip_whitespace": True,
        "populate_by_name": True
                    }