import bcrypt
from datetime import datetime, timedelta, timezone
from jose import jwt

SECRET_KEY = "club-management-secret-key-2026-8fK7mQ2xP9vL4sN6zR3tY5wA"
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_MINUTES = 30

def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password_bytes, salt)

    return hashed_password.decode("utf-8")


def verify_password(password: str, hashed_password: str) -> bool:
    password_bytes = password.encode("utf-8")
    hashed_password_bytes = hashed_password.encode("utf-8")

    return bcrypt.checkpw(password_bytes, hashed_password_bytes)

def create_access_token(user_id: int):
    expire = datetime.now(timezone.utc) + timedelta(minutes=JWT_EXPIRE_MINUTES)

    payload = {                 #payload là phần data bên trong jwt dùng để chứa thông tin sau khi đăng nhập
        "user_id": user_id,
        "exp": expire
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )