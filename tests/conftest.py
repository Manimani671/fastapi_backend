"""Pytest configuration and fixtures"""
import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """Create a test client for the FastAPI application."""
    return TestClient(app)


@pytest.fixture
def sample_user():
    """Sample user data for testing."""
    return {
        "name": "Test User",
        "email": "test@example.com",
        "password": "TestPassword123!"
    }


@pytest.fixture
def sample_restaurant():
    """Sample restaurant data for testing."""
    return {
        "id": 1,
        "name": "Test Restaurant",
        "cuisine": "Italian",
        "location": "New York",
        "description": "A great Italian restaurant",
        "rating": 4.5,
        "average_cost": 50.0,
        "image_url": "https://example.com/restaurant.jpg"
    }
