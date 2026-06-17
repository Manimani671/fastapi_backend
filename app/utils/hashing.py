
from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password: str):
   
    return pwd_context.hash(password)

def verify_password(text_password, hash_password_value):
    
    return pwd_context.verify(text_password, hash_password_value)