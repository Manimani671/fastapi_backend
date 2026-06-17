# Restaurant Management API

A modern FastAPI application for managing restaurants and user authentication with role-based access control.

## Features

- User authentication (register, login, forgot password, reset password)
- Role-based access control (admin, manager, user)
- User role is assigned automatically at registration; clients cannot choose a role
- OTP-based password recovery
- Restaurant management (CRUD operations)
- Search restaurants by name, cuisine, or location
- JWT token-based security
- SQLAlchemy ORM with PostgreSQL
- Password strength validation
- CORS support

## Project Structure

```
fastapi_project/
├── app/
│   ├── main.py                 # FastAPI app entry point
│   ├── core/
│   │   ├── config.py          # Configuration settings
│   │   └── database.py        # Database setup
│   ├── models/
│   │   ├── user.py            # User model
│   │   └── restaurant.py       # Restaurant model
│   ├── schemas/
│   │   ├── user.py            # User Pydantic schemas
│   │   └── restaurant.py       # Restaurant Pydantic schemas
│   ├── routers/
│   │   ├── auth.py            # Authentication endpoints
│   │   └── restaurants.py      # Restaurant endpoints
│   ├── services/
│   │   ├── auth_service.py    # Authentication business logic
│   │   ├── restaurant_service.py
│   │   └── user_service.py
│   ├── repositories/
│   │   ├── restaurant_repository.py
│   │   └── user_repository.py
│   ├── dependencies/
│   │   └── auth.py            # Auth utilities and dependencies
│   ├── exceptions/
│   │   ├── custome_exception.py
│   │   └── handlers.py
│   └── utils/
│       ├── hashing.py         # Hashing utilities
│       └── helpers.py         # Helper functions
├── tests/
│   ├── test_auth.py
│   ├── test_users.py
│   └── test_restaurants.py
├── .env                        # Environment variables
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Installation

1. Clone or create the project:
```bash
cd fastapi_project
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
   - Edit `.env` file with your PostgreSQL database credentials

5. Create database tables:
```bash
python -c "from app.core.database import Base, engine; Base.metadata.create_all(bind=engine)"
```

## Running the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- Base URL: `http://localhost:8000`
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Authentication
- `POST /auth/register` - Register a new user (role is assigned automatically and cannot be supplied by the client)
- `POST /auth/login` - User login
- `POST /auth/forgot-password` - Request OTP for password reset
- `POST /auth/reset-password` - Reset password with OTP

### Restaurants
- `GET /restaurants/` - List all restaurants (requires authentication)
- `GET /restaurants/search` - Search restaurants by name, cuisine, location (requires authentication)
- `GET /restaurants/{id}` - Get single restaurant by ID (requires authentication)
- `POST /restaurants/` - Add new restaurant (requires admin/manager role)
- `PUT /restaurants/{restaurant_id}` - Update restaurant (requires admin/manager role)
- `DELETE /restaurants/{restaurant_id}` - Delete restaurant (requires admin/manager role)

## Authentication

The API uses JWT tokens for authentication. To access protected endpoints:

1. Register a user: `POST /auth/register` (do not include a `role` field; the API assigns the default `user` role)

Example request body:
```json
{
  "name": "Test User",
  "email": "test@example.com",
  "password": "TestPassword123!"
}
```

2. Login: `POST /auth/login`
3. Use the returned `access_token` in the Authorization header:
   ```
   Authorization: Bearer <your_access_token>
   ```

## Password Requirements

Passwords must contain:
- At least one uppercase letter (A-Z)
- At least one lowercase letter (a-z)
- At least one digit (0-9)
- At least one special character (@$!%*?&)
- Minimum 8 characters length

## Error Handling

The API uses a comprehensive custom exception system with standardized error responses:

### Exception Classes
- **ResourceNotFound** (404) - Resource not found
- **EmailAlreadyExists** (400) - Email already registered
- **InvalidCredentials** (401) - Invalid login credentials
- **InvalidToken** (401) - Invalid or expired JWT token
- **AccessDenied** (403) - Insufficient permissions
- **InvalidOTP** (400) - Invalid OTP code
- **OTPExpired** (400) - OTP has expired
- **OTPNotFound** (400) - OTP not found or already used
- **InvalidPasswordStrength** (400) - Password doesn't meet requirements
- **DatabaseError** (500) - Database operation failed
- **ValidationError** (422) - Input validation failed

### Error Response Format
All errors follow a standardized JSON format:
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": {
      "field": "value"
    },
    "path": "/api/endpoint"
  }
}
```

## Testing

Run the tests:
```bash
pytest
```

Run tests with verbose output:
```bash
pytest -v
```

## Configuration

Update `.env` file with your settings:
- `DATABASE_URL` - PostgreSQL connection string
- `SECRET_KEY` - JWT secret key (change in production)
- `ALGORITHM` - JWT algorithm (default: HS256)

## Security Considerations

- Always use a strong `SECRET_KEY` in production
- Never commit `.env` file to version control
- Use HTTPS in production
- Keep dependencies updated
- Implement rate limiting for production
- Use environment-specific database configurations

## License

MIT License

## Support

For issues and questions, please open an issue on the repository.

