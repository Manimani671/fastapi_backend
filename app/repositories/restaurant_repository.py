from app.models.restaurant import Restaurant


def get_all_restaurants(db):
    return db.query(Restaurant).all()


def search_restaurants(db, name=None, cuisine=None, location=None):
    query = db.query(Restaurant)

    if name:
        query = query.filter(
            Restaurant.name.ilike(f"%{name}%")
        )

    if cuisine:
        query = query.filter(
            Restaurant.cuisine.ilike(f"%{cuisine}%")
        )

    if location:
        query = query.filter(
            Restaurant.location.ilike(f"%{location}%")
        )

    return query.all()


def get_restaurant_by_id(db, restaurant_id):
    return (
        db.query(Restaurant)
        .filter(Restaurant.id == restaurant_id)
        .first()
    )


def create_restaurant(db, restaurant_data):
    restaurant = Restaurant(
        **restaurant_data.model_dump()
    )

    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)

    return restaurant


def update_restaurant(db, restaurant, restaurant_data):
    for key, value in restaurant_data.model_dump().items():
        setattr(restaurant, key, value)

    db.commit()
    db.refresh(restaurant)

    return restaurant


def delete_restaurant(db, restaurant):
    db.delete(restaurant)
    db.commit()
