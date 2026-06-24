from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    weather_api_key: str = ""
    weather_base_url: str = ""
    project_name: str = ""
    redis_host: str = ""
    redis_port: int = 0
    redis_url: str = ""
    short_cache_expiration: int = 0
    long_cache_expiration: int = 0

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

settings = Settings()