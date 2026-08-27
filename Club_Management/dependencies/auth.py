from fastapi import Depends
from core.exceptions import unauthorized, forbidden
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from sqlalchemy.orm import Session

from db.database import get_db
from models.User import User
from core.security import SECRET_KEY, JWT_ALGORITHM


security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security), #Biến credentials sẽ chứa thông tin xác thực lấy từ HTTP request.
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[JWT_ALGORITHM]
        )

        user_id = payload.get("user_id")

        if user_id is None:
            unauthorized("Token không hợp lệ")

    except JWTError:
        unauthorized("Token không hợp lệ hoặc đã hết hạn")

    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        unauthorized("Người dùng không tồn tại")

    if not user.is_active:
        forbidden("Tài khoản không hoạt động")

    return user


def admin_required(
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "ADMIN":
        forbidden("Không có quyền truy cập")

    return current_user