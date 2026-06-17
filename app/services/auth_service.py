from fastapi.security import OAuth2PasswordRequestForm

from datetime import datetime, timedelta,timezone
import random

from app.repositories import user_repository
from app.exceptions import (
    EmailAlreadyExists,
    InvalidCredentials,
    UserNotFound,
    OTPNotFound,
    InvalidOTP,
    OTPExpired,
    DatabaseError,
)

from app.utils.hashing import (
    hash_password,
    verify_password
)

from app.core.security import (
    create_access_token
)


def register_user(
    db,
    user
):
    existing_user = user_repository.get_user_by_email(
        db,
        user.email
    )

    if existing_user:
        raise EmailAlreadyExists(user.email)

    try:
        new_user = user_repository.create_user(
            db,
            user.name,
            user.email,
            hash_password(user.password)
        )

        return new_user

    except Exception as e:
        db.rollback()
        raise DatabaseError("user registration", str(e))


def login_user(
    db,
    form_data: OAuth2PasswordRequestForm
):
    existing_user = user_repository.get_user_by_email(
        db,
        form_data.username
    )

    if not existing_user:
        raise InvalidCredentials()

    if not verify_password(
        form_data.password,
        existing_user.password
    ):
        raise InvalidCredentials()

    access_token = create_access_token(
        {
            "sub": existing_user.email,
            "user_id": existing_user.id,
            "role": existing_user.role
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


def forgot_password_service(
    db,
    request
):
    user = user_repository.get_user_by_email(
        db,
        request.email
    )

    if not user:
        raise UserNotFound()

    otp = str(
        random.randint(
            1000,
            9999
        )
    )

    user.otp = otp
    user.otp_expiry = (
        datetime.now()  
        + timedelta(minutes=5)
    )

    user_repository.update_user(db, user)

    return {
        "message": "OTP sent successfully"
    }


def reset_password_service(
    db,
    request
):
    user = user_repository.get_user_by_email(
        db,
        request.email
    )

    if not user:
        raise UserNotFound()

    if not user.otp:
        raise OTPNotFound()

    if user.otp != request.otp:
        raise InvalidOTP()

    if not user.otp_expiry:
        raise OTPExpired()

    if user.otp_expiry < datetime.now():
        raise OTPExpired()

    user.password = hash_password(
        request.new_password
    )

    user.otp = None
    user.otp_expiry = None

    user_repository.update_user(db, user)

    return {
        "message": "Your Successfully Changed Your Password"
    }
