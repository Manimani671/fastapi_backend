from fastapi import FastAPI
from app.routers.auth import router as auth_router
from app.routers.restaurants import router as restaurant_router
from app.core.middleware import setup_middleware
from app.core.database import engine
from app.models import Base
from app.exceptions import register_exception_handlers

app = FastAPI(
    title="Restaurant",
    description="API for managing restaurants and user authentication",
    version="1.0.0"
)

# Include routers
app.include_router(auth_router)
app.include_router(restaurant_router)

# Setup middleware and exception handlers
setup_middleware(app)
register_exception_handlers(app)


Base.metadata.create_all(bind=engine)

