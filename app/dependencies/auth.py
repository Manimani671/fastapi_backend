
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import (
    oauth2_scheme,
    verify_token
)
from app.exceptions import (
    InvalidToken,
    UserNotFound,
    AccessDenied,
)

from app.models.user import User


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    user_id = verify_token(token)

    if not user_id:
        raise InvalidToken()

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise UserNotFound(user_id)

    return user



def require_roles(*roles):

    def role_checker(
        current_user: User = Depends(get_current_user)
    ):
        if current_user.role not in roles:
            raise AccessDenied(required_role=", ".join(roles))

        return current_user

    return role_checker
