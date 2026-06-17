"""
Exception handlers and validation utilities for the FastAPI application.
Includes regex patterns and validation functions for input sanitization.
"""

import re
from typing import Callable

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.exceptions.custome_exception import AppException


# ============================================================================
# REGEX PATTERNS FOR VALIDATION
# ============================================================================

class ValidationPatterns:
    """Collection of regex patterns for input validation."""

    # Email validation pattern (RFC 5322 simplified)
    EMAIL_PATTERN = re.compile(
        r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    )

    # Password strength pattern: at least 8 chars, 1 uppercase, 1 lowercase, 1 digit, 1 special char
    PASSWORD_PATTERN = re.compile(
        r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"
    )

    # Username pattern: alphanumeric and underscore, 3-32 chars
    USERNAME_PATTERN = re.compile(r"^[a-zA-Z0-9_]{3,32}$")

    # Name pattern: letters, spaces, hyphens, 2-100 chars
    NAME_PATTERN = re.compile(r"^[a-zA-Z\s\-]{2,100}$")

    # Phone pattern: basic international format
    PHONE_PATTERN = re.compile(r"^\+?1?\d{9,15}$")

    # URL pattern
    URL_PATTERN = re.compile(
        r"^https?://(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&/=]*)$"
    )

    # Cuisine type pattern: alphanumeric, spaces, hyphens
    CUISINE_PATTERN = re.compile(r"^[a-zA-Z0-9\s\-]{2,50}$")

    # Location pattern: alphanumeric, spaces, commas, hyphens
    LOCATION_PATTERN = re.compile(r"^[a-zA-Z0-9\s,\-\.]{3,100}$")


# ============================================================================
# VALIDATION FUNCTIONS
# ============================================================================

class Validators:
    """Collection of validation functions using regex patterns."""

    @staticmethod
    def is_valid_email(email: str) -> bool:
        """Validate email format."""
        if not email or len(email) > 254:
            return False
        return ValidationPatterns.EMAIL_PATTERN.match(email) is not None

    @staticmethod
    def is_valid_password(password: str) -> bool:
        """
        Validate password strength.
        Requirements:
        - Minimum 8 characters
        - At least one uppercase letter
        - At least one lowercase letter
        - At least one digit
        - At least one special character (@$!%*?&)
        """
        if not password:
            return False
        return ValidationPatterns.PASSWORD_PATTERN.match(password) is not None

    @staticmethod
    def is_valid_username(username: str) -> bool:
        """Validate username format (3-32 alphanumeric and underscore)."""
        if not username:
            return False
        return ValidationPatterns.USERNAME_PATTERN.match(username) is not None

    @staticmethod
    def is_valid_name(name: str) -> bool:
        """Validate name format (letters, spaces, hyphens, 2-100 chars)."""
        if not name or len(name) > 100:
            return False
        return ValidationPatterns.NAME_PATTERN.match(name) is not None

    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        """Validate phone number format."""
        if not phone:
            return False
        return ValidationPatterns.PHONE_PATTERN.match(phone) is not None

    @staticmethod
    def is_valid_url(url: str) -> bool:
        """Validate URL format."""
        if not url:
            return False
        return ValidationPatterns.URL_PATTERN.match(url) is not None

    @staticmethod
    def is_valid_cuisine(cuisine: str) -> bool:
        """Validate cuisine type format."""
        if not cuisine or len(cuisine) > 50:
            return False
        return ValidationPatterns.CUISINE_PATTERN.match(cuisine) is not None

    @staticmethod
    def is_valid_location(location: str) -> bool:
        """Validate location format."""
        if not location or len(location) > 100:
            return False
        return ValidationPatterns.LOCATION_PATTERN.match(location) is not None

    @staticmethod
    def sanitize_string(value: str, max_length: int = 255) -> str:
        """Sanitize string input by removing leading/trailing whitespace."""
        if not value:
            return ""
        sanitized = value.strip()
        return sanitized[:max_length] if len(sanitized) > max_length else sanitized


# ============================================================================
# EXCEPTION HANDLERS
# ============================================================================

def register_exception_handlers(app: FastAPI) -> None:
    """
    Register all custom exception handlers with the FastAPI application.

    Args:
        app: FastAPI application instance
    """

    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException):
        """Handle custom application exceptions."""
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": {
                    "code": exc.error_code,
                    "message": exc.message,
                    "details": exc.details if exc.details else None,
                    "path": str(request.url.path),
                }
            },
        )

    @app.exception_handler(ValueError)
    async def value_error_handler(request: Request, exc: ValueError):
        """Handle ValueError exceptions."""
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "error": {
                    "code": "VALUE_ERROR",
                    "message": str(exc),
                    "path": str(request.url.path),
                }
            },
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        """Handle unexpected exceptions."""
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "error": {
                    "code": "INTERNAL_SERVER_ERROR",
                    "message": "An unexpected error occurred",
                    "path": str(request.url.path),
                }
            },
        )
