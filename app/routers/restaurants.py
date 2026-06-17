
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.restaurant import Restaurant as RestSchema

from app.dependencies.auth import (
    get_current_user,
    require_roles
)

from app.services.restaurant_service import (
    get_all_restaurants,
    search_restaurants_service,
    get_restaurant_by_id,
    create_restaurant,
    update_restaurant_service,
    delete_restaurant_service
)

router = APIRouter(
    prefix="/restaurants",
    tags=["Restaurants"]
)


@router.get("/")
def get_restaurants(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_all_restaurants(db)


@router.get("/search")
def search_restaurants(
    name: str | None = Query(None),
    cuisine: str | None = Query(None),
    location: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return search_restaurants_service(
        db,
        name,
        cuisine,
        location
    )


@router.get("/{restaurant_id}")
def get_single_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_restaurant_by_id(
        db,
        restaurant_id
    )


@router.post("/")
def add_restaurant(
    restaurant: RestSchema,
    db: Session = Depends(get_db),
      current_user=Depends(
        require_roles("admin", "manager")
    )
):
    return create_restaurant(
        db,
        restaurant
    )


@router.put("/{restaurant_id}")
def update_restaurant(
    restaurant_id: int,
    restaurant: RestSchema,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin","manager"))
):
    return update_restaurant_service(
        db,
        restaurant_id,
        restaurant
    )


@router.delete("/{restaurant_id}")
def delete_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("admin","manager"))
):
    return delete_restaurant_service(
        db,
        restaurant_id
    )