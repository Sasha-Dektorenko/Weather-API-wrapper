from fastapi import FastAPI
from .routes import weather_router
from .core.exc_handler import setup_exception_handler
import uvicorn
import logging

logger = logging.getLogger(__name__)

app = FastAPI()

# Setup exception handlers
setup_exception_handler(app)

# Include routers
app.include_router(weather_router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)