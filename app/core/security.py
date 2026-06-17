from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext
from datetime import datetime,timedelta,timezone
from jose import jwt,JWTError
from app.core.config import SECRET_KEY, ALGORITHM
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"

)

def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(days=1,hours=23,minutes=20,seconds=30,microseconds=90)

    to_encode.update({
        "exp": expire
    })

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

# auth2password 
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="auth/login"
)
# jwt verify 
def verify_token(token: str):

    try:
        payload = jwt.decode(           
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )                                      

        user_id = payload.get("user_id")

        if user_id is None:
            return None

        return user_id

    except JWTError:
        return None