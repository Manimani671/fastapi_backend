from app.repositories import user_repository
from app.exceptions import UserNotFound


def get_all_users(db):
    return user_repository.get_all_users(db)


def get_user_by_id(db, user_id):
    user = user_repository.get_user_by_id(
        db,
        user_id
    )

    if not user:
        raise UserNotFound(user_id)

    return user
