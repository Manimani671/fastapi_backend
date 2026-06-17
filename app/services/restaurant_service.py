from app.repositories import restaurant_repository
from app.exceptions import (
    NoRestaurantsFound,
    RestaurantNotFound,
)


def get_all_restaurants(db):
    return restaurant_repository.get_all_restaurants(db)


def search_restaurants_service(
    db,
    name=None,
    cuisine=None,
    location=None
):
    restaurants = restaurant_repository.search_restaurants(
        db,
        name,
        cuisine,
        location
    )

    if not restaurants:
        raise NoRestaurantsFound()

    return restaurants


def get_restaurant_by_id(
    db,
    restaurant_id
):
    restaurant = restaurant_repository.get_restaurant_by_id(
        db,
        restaurant_id
    )

    if not restaurant:
        raise RestaurantNotFound(restaurant_id)

    return restaurant


def create_restaurant(
    db,
    restaurant_data
):
    return restaurant_repository.create_restaurant(
        db,
        restaurant_data
    )


def update_restaurant_service(
    db,
    restaurant_id,
    restaurant_data
):
    restaurant = restaurant_repository.get_restaurant_by_id(
        db,
        restaurant_id
    )

    if not restaurant:
        raise RestaurantNotFound(restaurant_id)

    return restaurant_repository.update_restaurant(
        db,
        restaurant,
        restaurant_data
    )


def delete_restaurant_service(
    db,
    restaurant_id
):
    restaurant = restaurant_repository.get_restaurant_by_id(
        db,
        restaurant_id
    )

    if not restaurant:
        raise RestaurantNotFound(restaurant_id)

    restaurant_repository.delete_restaurant(
        db,
        restaurant
    )

    return {
        "message": "Restaurant deleted successfully"
    }
