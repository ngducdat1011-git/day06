from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import User
from schemas.User import UserResponse
from dependencies.auth import get_current_user, admin_required

from db.database import get_db
from services import user as user_service

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.get("/", response_model=list[UserResponse])
def get_users(
    name: str | None = None,
    email: str | None = None,
    is_active: bool | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_required)
):
    return user_service.get_users(db, name, email, is_active)