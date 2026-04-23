"""
Custom exceptions for the weather API application
"""


class BaseAppException(Exception):
    """Base exception for all application-specific errors"""
    def __init__(self, detail: str, status_code: int = 500):
        self.status_code = status_code
        self.detail = detail
        super().__init__(detail)


class ResourceNotFoundException(BaseAppException):
    """Exception raised when a requested resource is not found"""
    def __init__(self, detail: str = "Resource not found"):
        super().__init__(detail, status_code=404)


class ExternalAPIException(BaseAppException):
    """Exception raised when an external API call fails"""
    def __init__(self, detail: str = "External API error"):
        super().__init__(detail, status_code=502)


class APITimeoutException(BaseAppException):
    """Exception raised when an external API call times out"""
    def __init__(self, detail: str = "External API request timed out"):
        super().__init__(detail, status_code=504)


class APIConnectionException(BaseAppException):
    """Exception raised when an external API connection fails"""
    def __init__(self, detail: str = "Failed to connect to external API"):
        super().__init__(detail, status_code=503)


class ValidationException(BaseAppException):
    """Exception raised for validation errors"""
    def __init__(self, detail: str = "Validation error"):
        super().__init__(detail, status_code=422)


class InvalidInputException(BaseAppException):
    """Exception raised for invalid input data"""
    def __init__(self, detail: str = "Invalid input data"):
        super().__init__(detail, status_code=400)
        



