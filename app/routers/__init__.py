"""API routers package"""
from app.routers.auth import router as auth_router
from app.routers.restaurants import router as restaurant_router

__all__ = ["auth_router", "restaurant_router"]

