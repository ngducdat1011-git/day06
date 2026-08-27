from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from db.database import get_db
from models import User

from schemas.Activity import (
    ClubActivityCreate,
    ClubActivityResponse,
    ClubActivityUpdate,
    ClubActivityAssign,
    StatusEnum,
    PriorityEnum
)

from dependencies.auth import get_current_user
from services import activity as activity_service

from services import activity as activity_service


router = APIRouter(
    tags=["Activities"]
)

@router.post("/club/{club_id}/activities", response_model=list[ClubActivityResponse])
def create_club_activity(club_id: int, activity_data: ClubActivityCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return activity_service.create_club_activity(db, current_user, club_id, activity_data)


@router.get("/club/{club_id}/activities", response_model=list[ClubActivityResponse])
def get_club_activities(
    club_id: int,
    status: StatusEnum | None = Query(default=None),
    priority: PriorityEnum | None = Query(default=None),
    assignee_id: int | None = Query(default=None),
    search: str | None = Query(default=None),
    limit: int = Query(default=10, ge=1),
    offset: int = Query(default=0, ge=0),
    sort_by: str = Query(default="created_at"),
    order: str = Query(default="desc"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return activity_service.get_club_activities(db, current_user, club_id, status, priority, assignee_id, search, sort_by, order, limit, offset)


@router.get("/activities/{activity_id}", response_model=ClubActivityResponse)
def get_activity_detail(activity_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
        
    return activity_service.get_activity_detail(
        db, current_user, activity_id
    )


@router.patch("/activities/{activity_id}", response_model=ClubActivityResponse)
def update_activity(
    activity_id: int,
    activity_data: ClubActivityUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return activity_service.update_activity(
        db, current_user, activity_id, activity_data
    )


@router.delete("/activities/{activity_id}")
def delete_activity(activity_id: int,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    
    activity_service.delete_activity(
        db, current_user, activity_id
    )
    return {"detail": "Đã xóa hoạt động câu lạc bộ thành công"}


@router.patch("/activities/{activity_id}/assign", response_model=ClubActivityResponse)
def assign_activity(
    activity_id: int,
    data: ClubActivityAssign,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return activity_service.assign_activity(
        db, current_user, activity_id, data
    )