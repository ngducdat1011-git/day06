from fastapi import APIRouter, Depends, Query
from core.exceptions import bad_request
from sqlalchemy.orm import Session
from pydantic import BaseModel
from db.database import get_db
from models import User
from schemas import ClubCreate, ClubUpdate, ClubResponse, ClubMemberResponse
from dependencies.auth import get_current_user
from services import club as club_service

router = APIRouter(prefix="/clubs", tags=["Clubs"])


class MemberAddRequest(BaseModel):
    user_id: int


@router.post("/", response_model=ClubResponse)
def create_club(club: ClubCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not club.name.strip():
        bad_request("Tên câu lạc bộ không được để trống")
    return club_service.create_club(db, current_user, club.name, club.description)


@router.get("/", response_model=list[ClubResponse])
def get_clubs(search: str | None = Query(default=None), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return club_service.get_clubs(db, current_user, search)


@router.get("/{club_id}", response_model=ClubResponse)
def get_club_detail(club_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return club_service.get_club_detail(db, current_user, club_id)


@router.put("/{club_id}", response_model=ClubResponse)
def update_club(club_id: int, club_data: ClubCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    
    if not club_data.name.strip():
        bad_request("Tên câu lạc bộ không được để trống")
        
    return club_service.update_club(db, current_user, club_id, club_data.name, club_data.description)


@router.patch("/{club_id}", response_model=ClubResponse)
def patch_club(club_id: int, club_data: ClubUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return club_service.patch_club(db, current_user, club_id, club_data.model_dump(exclude_unset=True))


@router.delete("/{club_id}")
def delete_club(club_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    club_service.delete_club(db, current_user, club_id)
    return {"detail": "Đã xóa câu lạc bộ"}


@router.get("/{club_id}/members", response_model=list[ClubMemberResponse])
def get_club_members(club_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return club_service.get_club_members(db,current_user,club_id)


@router.post("/{club_id}/members", response_model=ClubMemberResponse)
def add_club_member(club_id: int, member_data: MemberAddRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return club_service.add_club_member(db,current_user,club_id,member_data.user_id)


@router.delete("/{club_id}/members/{user_id}")
def remove_club_member(club_id: int, user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    club_service.remove_club_member(db, current_user, club_id, user_id)
    return {"detail": "Đã xóa thành viên thành công"}


