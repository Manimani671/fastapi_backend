"""
Custom exception classes for the FastAPI application.
Handles domain-specific errors with appropriate HTTP status codes and messages.
"""

from typing import Optional, Any, Dict


class AppException(Exception):
    """Base exception class for all custom application exceptions."""

    def __init__(
        self,
        message: str,
        status_code: int = 500,
        error_code: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code or self.__class__.__name__
        self.details = details or {}
        super().__init__(self.message)


class ResourceNotFound(AppException):
    """Raised when a requested resource is not found."""

    def __init__(self, resource: str, resource_id: Optional[str] = None):
        message = f"{resource} not found"
        if resource_id:
            message += f" (ID: {resource_id})"
        super().__init__(message, status_code=404, error_code="RESOURCE_NOT_FOUND")
        self.details = {"resource": resource, "resource_id": resource_id}


class EmailAlreadyExists(AppException):
    """Raised when attempting to register with an email that already exists."""

    def __init__(self, email: str):
        super().__init__(
            message=f"Email '{email}' already exists",
            status_code=400,
            error_code="EMAIL_ALREADY_EXISTS",
        )
        self.details = {"email": email}


class InvalidCredentials(AppException):
    """Raised when login credentials are invalid."""

    def __init__(self, reason: str = "Invalid email or password"):
        super().__init__(
            message=reason,
            status_code=401,
            error_code="INVALID_CREDENTIALS",
        )
        self.details = {"reason": reason}


class InvalidToken(AppException):
    """Raised when the provided JWT token is invalid or expired."""

    def __init__(self, reason: str = "Invalid or expired token"):
        super().__init__(
            message=reason,
            status_code=401,
            error_code="INVALID_TOKEN",
        )
        self.details = {"reason": reason}


class AccessDenied(AppException):
    """Raised when user lacks required permissions."""

    def __init__(self, required_role: Optional[str] = None):
        message = "Access denied"
        if required_role:
            message += f" (required role: {required_role})"
        super().__init__(
            message=message,
            status_code=403,
            error_code="ACCESS_DENIED",
        )
        self.details = {"required_role": required_role}


class InvalidOTP(AppException):
    """Raised when the provided OTP is invalid."""

    def __init__(self):
        super().__init__(
            message="Invalid OTP",
            status_code=400,
            error_code="INVALID_OTP",
        )


class OTPExpired(AppException):
    """Raised when the OTP has expired."""

    def __init__(self):
        super().__init__(
            message="OTP has expired",
            status_code=400,
            error_code="OTP_EXPIRED",
        )


class OTPNotFound(AppException):
    """Raised when no OTP is found or it has already been used."""

    def __init__(self):
        super().__init__(
            message="OTP not found or already used",
            status_code=400,
            error_code="OTP_NOT_FOUND",
        )


class InvalidPasswordStrength(AppException):
    """Raised when password does not meet strength requirements."""

    def __init__(self, reason: str = "Password does not meet strength requirements"):
        super().__init__(
            message=reason,
            status_code=400,
            error_code="INVALID_PASSWORD_STRENGTH",
        )
        self.details = {"reason": reason}


class DatabaseError(AppException):
    """Raised when a database operation fails."""

    def __init__(self, operation: str, error: Optional[str] = None):
        message = f"Database error during {operation}"
        if error:
            message += f": {error}"
        super().__init__(
            message=message,
            status_code=500,
            error_code="DATABASE_ERROR",
        )
        self.details = {"operation": operation, "error": error}


class ValidationError(AppException):
    """Raised when input validation fails."""

    def __init__(self, field: str, message: str):
        super().__init__(
            message=f"Validation error for '{field}': {message}",
            status_code=422,
            error_code="VALIDATION_ERROR",
        )
        self.details = {"field": field, "message": message}


class UserNotFound(ResourceNotFound):
    """Raised when a user is not found."""

    def __init__(self, user_id: Optional[str] = None):
        super().__init__("User", user_id)
        self.error_code = "USER_NOT_FOUND"


class RestaurantNotFound(ResourceNotFound):
    """Raised when a restaurant is not found."""

    def __init__(self, restaurant_id: Optional[str] = None):
        super().__init__("Restaurant", restaurant_id)
        self.error_code = "RESTAURANT_NOT_FOUND"


class NoRestaurantsFound(AppException):
    """Raised when no restaurants match the search criteria."""

    def __init__(self):
        super().__init__(
            message="No restaurants found matching the criteria",
            status_code=404,
            error_code="NO_RESTAURANTS_FOUND",
        )
