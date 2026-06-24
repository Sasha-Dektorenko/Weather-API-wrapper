from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from loguru import logger
from .core.config import settings
from .routes.weather_route import weather_router
from .routes.health_route import health_router
from .core.exc_handler import setup_exception_handler
from .core.rate_limiter import limiter
import uvicorn

app = FastAPI(
    title=settings.project_name or "Weather API",
    description="A microservice for fetching and caching weather data.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

setup_exception_handler(app)

app.include_router(health_router)
app.include_router(weather_router)

@app.on_event("startup")
async def startup_event():
    logger.info("Starting Weather API...")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)