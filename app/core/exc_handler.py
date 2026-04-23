"""
Exception handler setup for FastAPI application
"""
import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from httpx import HTTPStatusError, TimeoutException, ConnectError
from .exceptions import BaseAppException

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def setup_exception_handler(app: FastAPI) -> None:
    """Register all exception handlers with the FastAPI app"""
    
    @app.exception_handler(BaseAppException)
    async def app_exception_handler(request: Request, exc: BaseAppException):
        """Handle custom application exceptions"""
        logger.error(f"Application error: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail, "error_type": exc.__class__.__name__}
        )
    
    @app.exception_handler(HTTPStatusError)
    async def httpx_error_handler(request: Request, exc: HTTPStatusError):
        """Handle HTTP errors from external weather API"""
        status_code = exc.response.status_code
        
        error_messages = {
            400: "Incorrect request parameters.",
            401: "Invalid API key.",
            403: "Access to API is forbidden.",
            404: "City not found.",
            429: "Too many requests. Please try again later.",
            500: "Weather service error.",
            503: "Weather service is temporarily unavailable.",
        }
        
        detail = error_messages.get(status_code, f"External API error: HTTP {status_code}")
        
        logger.error(f"External API error: HTTP {status_code} - {exc}")
        
        return JSONResponse(
            status_code=status_code,
            content={"detail": detail, "error_type": "ExternalAPIError"}
        )
    
    
    
   
