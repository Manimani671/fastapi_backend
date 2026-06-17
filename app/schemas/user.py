
from pydantic import BaseModel, ConfigDict, EmailStr, field_validator, Field
from app.utils.validators import (
    validate_name,
    validate_password_strength
)


class UserRegister(BaseModel):
    model_config = ConfigDict(extra="forbid")  

    name: str
    email: EmailStr
    password: str = Field(
        min_length=8,
        max_length=72
    )

    @field_validator("password")
    @classmethod
    def validate_password(cls, value):
        return validate_password_strength(value)

    @field_validator("name")
    @classmethod
    def validate_user_name(cls, value):
        return validate_name(value)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    email: EmailStr
    otp: str
    new_password: str = Field(
        min_length=8,
        max_length=72
    )

    @field_validator("new_password")
    @classmethod
    def validate_password(cls, value):
        return validate_password_strength(value)
    