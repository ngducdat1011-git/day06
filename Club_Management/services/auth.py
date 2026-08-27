from datetime import datetime, timedelta, timezone
import re
from jose import jwt
from sqlalchemy.orm import Session

from models import User
from schemas.User import UserCreate, UserLogin

from core.security import (
    hash_password,
    verify_password,
    SECRET_KEY,
    JWT_ALGORITHM
)

from core.exceptions import (
    bad_request,
    unauthorized,
    forbidden,
    conflict
)


def validate_email(email: str):
    if not email or not email.strip():
        bad_request("Email không được để trống")

    email = email.strip()

    if " " in email:
        bad_request("Email không được chứa khoảng trắng")

    email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if not re.match(email_pattern, email):
        bad_request("Email không đúng định dạng")

    return email.lower()



def register_user(db: Session,user: UserCreate):
    email = validate_email(user.email)
    
    if not user.full_name or not user.full_name.strip():
        bad_request("Họ tên không được để trống")
            
    if not user.password or not user.password.strip():
        bad_request("Mật khẩu không được để trống")
        
    existing_user = db.query(User).filter(User.email == email).first()
    
    if existing_user:
        conflict("Email đã tồn tại")
        
    new_user = User(
        email = email,
        full_name = user.full_name,
        password_hash = hash_password(user.password),
        role = "USER",
        is_active = True
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user



def login_user(db: Session, user: UserLogin):
    email = validate_email(user.email)
    
    if not user.password or not user.password.strip():
        bad_request("Mật khẩu không được để trống")
        
    existing_user = db.query(User).filter(User.email == user.email).first()
    
    if not existing_user:
        unauthorized("Tài khoản chưa được đăng ký")
            
    if not existing_user.is_active:
        forbidden("Tài khoản đã bị vô hiệu hóa")
    
    if not verify_password(user.password, existing_user.password_hash):
        unauthorized("Email hoặc mật khẩu không đúng")
        
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    
    access_token = jwt.encode(
            {
                "user_id": existing_user.id,
                "role": existing_user.role,
                "exp": expire
            },
            SECRET_KEY,
            algorithm=JWT_ALGORITHM
        )
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }