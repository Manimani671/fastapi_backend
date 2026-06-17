"""
Exceptions module for the FastAPI application.
Provides custom exception classes, handlers, and validation utilities.
"""

# Custom Exceptions
from app.exceptions.custome_exception import (
    AppException,
    ResourceNotFound,
    EmailAlreadyExists,
    InvalidCredentials,
    InvalidToken,
    AccessDenied,
    InvalidOTP,
    OTPExpired,
    OTPNotFound,
    InvalidPasswordStrength,
    DatabaseError,
    ValidationError,
    UserNotFound,
    RestaurantNotFound,
    NoRestaurantsFound,
)

# Handlers and Validators
from app.exceptions.handlers import (
    register_exception_handlers,
    ValidationPatterns,
    Validators,
)

__all__ = [
    # Base Exception
    "AppException",
    # Resource Exceptions
    "ResourceNotFound",
    "UserNotFound",
    "RestaurantNotFound",
    "NoRestaurantsFound",
    # Authentication Exceptions
    "EmailAlreadyExists",
    "InvalidCredentials",
    "InvalidToken",
    "AccessDenied",
    # OTP Exceptions
    "InvalidOTP",
    "OTPExpired",
    "OTPNotFound",
    # Validation Exceptions
    "InvalidPasswordStrength",
    "ValidationError",
    # Database Exceptions
    "DatabaseError",
    # Handlers and Validators
    "register_exception_handlers",
    "ValidationPatterns",
    "Validators",
]
