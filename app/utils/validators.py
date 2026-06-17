import re


PASSWORD_PATTERN = re.compile(
    r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$"
)

NAME_PATTERN = re.compile(
    r"^[A-Za-z ]{3,50}$"
)

def validate_password_strength(value: str):
    if not PASSWORD_PATTERN.match(value):
        raise ValueError(
            "Password must contain uppercase, lowercase, digit, special character and be at least 8 characters long."
        )
    return value


def validate_name(value: str):
    if not NAME_PATTERN.match(value):
        raise ValueError(
            "Name must contain only letters and spaces, and be between 3 and 50 characters."
        )
    return value