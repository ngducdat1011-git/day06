from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from schemas.User import UserResponse, UserCreate, UserLogin
from db.database import get_db
from services import auth as auth_service

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    return auth_service.new_user(db, user)


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    return auth_service.login_user(db, user)



