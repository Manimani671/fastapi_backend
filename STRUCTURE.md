# Project Organization Summary

Your code has been organized according to the FastAPI project structure. Here's where each component is located:

## 📁 File Organization

### Core Application (`app/`)
- **`main.py`** - FastAPI application entry point with router includes and middleware setup
- **`core/`**
  - `config.py` - JWT configuration constants
  - `database.py` - SQLAlchemy setup, engine creation, SessionLocal, and get_db dependency
  
### Database Layer
- **`models/`** - SQLAlchemy ORM models
  - `user.py` - User model with email, password, role, OTP fields
  - `restaurant.py` - Restaurant model with cuisine, location, rating, etc.
  
### Validation Schemas (`schemas/`)
- **`user.py`** - Pydantic schemas for user operations (UserRegister, UserLogin, UserResponse, Token, password reset schemas)
- **`restaurant.py`** - Pydantic schema for restaurant validation

### Business Logic
- **`routers/`** - API endpoints
  - `auth.py` - Authentication endpoints (register, login, forgot-password, reset-password)
  - `restaurants.py` - Restaurant CRUD endpoints with search functionality

- **`services/`** - Business logic layer
  - `auth_service.py` - Authentication and password recovery logic
  - `restaurant_service.py` - Restaurant business logic
  - `user_service.py` - User retrieval and validation logic

- **`repositories/`** - Database access layer
  - `restaurant_repository.py` - Direct restaurant database queries and CRUD operations
  - `user_repository.py` - Direct user database queries and persistence functions

- **`dependencies/`**
  - `auth.py` - Authentication utilities and dependencies:
    - JWT token verification
    - OAuth2 Bearer token scheme
    - `get_current_user` dependency
    - `require_roles` role-based access control

- **`exceptions/`** - Custom exception classes and handlers
  - `custome_exception.py` - Custom exception classes with standardized error handling:
    - `AppException` - Base exception with status_code, error_code, message, details
    - `ResourceNotFound`, `UserNotFound`, `RestaurantNotFound` - 404 errors
    - `EmailAlreadyExists`, `InvalidPasswordStrength` - 400 validation errors
    - `InvalidCredentials`, `InvalidToken` - 401 authentication errors
    - `AccessDenied` - 403 authorization error
    - `InvalidOTP`, `OTPExpired`, `OTPNotFound` - OTP-related 400 errors
    - `DatabaseError` - 500 database operation errors
    - `ValidationError` - 422 input validation errors
  - `handlers.py` - FastAPI exception handlers and validation utilities:
    - `register_exception_handlers()` - Registers all exception handlers with FastAPI
    - `ValidationPatterns` - Regex patterns for email, password, username, phone, URL, etc.
    - `Validators` - Validation functions using regex patterns
    - Exception handler function that converts `AppException` to standardized JSON responses

### Utilities (`utils/`)
- **`hashing.py`** - Hash functions (SHA-256, HMAC)
- **`helpers.py`** - Utility functions (pagination, timestamp generation, response formatting)

### Tests (`tests/`)
- **`test_auth.py`** - Authentication endpoint tests
- **`test_users.py`** - User endpoint tests  
- **`test_restaurants.py`** - Restaurant endpoint tests
- **`conftest.py`** - Pytest fixtures and configuration

## 🔑 Key Features Implemented

### Authentication
- User registration with email and password validation
- Login with JWT token generation
- Forgot password with OTP generation
- Password reset with OTP verification
- Password strength validation (uppercase, lowercase, digit, special char, 8+ chars)

### Authorization
- Role-based access control (admin, manager, user)
- Protected endpoints requiring authentication
- Admin/manager-only operations for restaurant management

### Restaurant Management
- List all restaurants (paginated)
- Search restaurants by name, cuisine, or location
- CRUD operations for restaurants (create, read, update, delete)
- Role-based restrictions on write operations

## 🗂️ Database Models

### User Model
```
- id (Primary Key)
- name (String)
- email (String, Unique)
- password (String, Hashed)
- role (String, default: "user")
- otp (String, Optional)
- otp_expiry (DateTime, Optional)
- is_active (Boolean)
```

### Restaurant Model
```
- id (Primary Key)
- name (String)
- cuisine (String)
- location (String)
- description (String, Optional)
- rating (Float, Optional)
- average_cost (Float, Optional)
- image_url (String)
```

## 📋 Configuration Files

- **`.env`** - Environment variables for database and JWT secrets
- **`.env.example`** - Example configuration template
- **`requirements.txt`** - Python package dependencies
- **`pytest.ini`** - Pytest configuration
- **`.gitignore`** - Git ignore patterns
- **`alembic.ini`** - Database migration configuration
- **`README.md`** - Project documentation

## 🏗️ Three-Layer Architecture

The application follows a clean three-layer architecture:

1. **Router Layer** (`routers/`) 
   - Handles HTTP request/response parsing
   - Validates request parameters and schemas
   - Calls service layer functions
   - Returns HTTP responses with appropriate status codes

2. **Service Layer** (`services/`)
   - Contains business logic and validation
   - Raises custom exceptions for error conditions
   - Calls repository layer for data access
   - No direct database access

3. **Repository Layer** (`repositories/`)
   - Encapsulates all database operations
   - Provides clean data access interface
   - No HTTP concerns, only data persistence
   - Simplifies testing and future database changes

**Benefits:**
- Clear separation of concerns
- Easy to test each layer independently
- Flexible to swap implementations
- Business logic is database-agnostic
- Consistent error handling across the application

## 🛡️ Exception Handling

All errors are handled through a unified custom exception system:

1. **Custom Exceptions** (`app/exceptions/custome_exception.py`)
   - Domain-specific exception classes inheriting from `AppException`
   - Each exception has: status_code, error_code, message, details
   - Exceptions are raised in service/dependency layers

2. **Exception Handlers** (`app/exceptions/handlers.py`)
   - Converts `AppException` instances to standardized JSON responses
   - Registered with FastAPI in `main.py` via `register_exception_handlers()`
   - Provides consistent error response format across all endpoints
   - Includes validation utilities with regex patterns

3. **Error Response Format**
   ```json
   {
     "error": {
       "code": "ERROR_CODE",
       "message": "Descriptive error message",
       "details": { "field": "value" },
       "path": "/api/endpoint"
     }
   }
   ```

**Error Code Mapping:**
- 400: Bad Request (validation, invalid input)
- 401: Unauthorized (authentication failures)
- 403: Forbidden (insufficient permissions)
- 404: Not Found (resource doesn't exist)
- 422: Unprocessable Entity (input validation)
- 500: Internal Server Error (database/unexpected errors)

## 🚀 Next Steps

1. Update `.env` with your PostgreSQL credentials
2. Install dependencies: `pip install -r requirements.txt`
3. Create database tables: `python -c "from app.core.database import Base, engine; Base.metadata.create_all(bind=engine)"`
4. Run the application: `uvicorn app.main:app --reload`
5. Access API documentation: `http://localhost:8000/docs`

## 📝 Code Quality

- Pydantic validation for request/response schemas
- Password strength validation
- Role-based access control
- Error handling with appropriate HTTP status codes
- Type hints throughout the codebase
- Docstrings for functions and modules
