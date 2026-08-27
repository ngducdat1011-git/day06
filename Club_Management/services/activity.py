from sqlalchemy.orm import Session
from core.exceptions import (
    bad_request,
    forbidden,
    not_found
)
from models import User
from models.Activity import ClubActivity
from services.club import get_club_or_404, is_club_member
from schemas.Activity import (
    ClubActivityUpdate,
    ClubActivityAssign
)
from enum import Enum


def create_club_activity(db: Session, current_user: User, club_id: int, activity_data):
    club = get_club_or_404(db, club_id)
    if not is_club_member(db, club, current_user.id):
        forbidden("Chỉ thành viên mới được tạo hoạt động")

    if activity_data.assignee_id and not is_club_member(db, club, activity_data.assignee_id):
        bad_request("Người được giao phải là thành viên câu lạc bộ")

    new_activity = ClubActivity(
        club_id=club_id,
        title=activity_data.title,
        description=activity_data.description,
        assignee_id=activity_data.assignee_id,
        status=activity_data.status,
        priority=activity_data.priority,
        due_date=activity_data.due_date
    )
    db.add(new_activity)
    db.commit()
    db.refresh(new_activity)
    
    return new_activity


def get_club_activities(
    db: Session, 
    current_user: User, 
    club_id: int,
    status: str | None, 
    priority: str | None, 
    assignee_id: int | None, 
    search: str | None,
    sort_by: str,
    order: str, 
    limit: int, 
    offset: int
):
    club = get_club_or_404(db, club_id)
    
    if not is_club_member(db, club, current_user.id):
        forbidden(
        "Chỉ thành viên mới xem được hoạt động"
    )

    query = db.query(ClubActivity).filter(ClubActivity.club_id == club_id)
    
    if status:
        query = query.filter(ClubActivity.status == status)
    if priority:
        query = query.filter(ClubActivity.priority == priority)
    if assignee_id is not None:
        query = query.filter(ClubActivity.assignee_id == assignee_id)
    if search:
        query = query.filter(ClubActivity.title.ilike(f"%{search}%"))
        

    if sort_by == "created_at":
        sort_column = ClubActivity.created_at

    elif sort_by == "due_date":
        sort_column = ClubActivity.due_date

    else:
        bad_request("Cột sắp xếp không hợp lệ")

#Chọn thứ tự sắp xếp
    if order == "asc":
        query = query.order_by(
            sort_column.asc()
        )

    elif order == "desc":
        query = query.order_by(
            sort_column.desc()
        )

    else:
        bad_request(
        "Thứ tự sắp xếp phải là asc hoặc desc"
    )

    return query.offset(offset).limit(limit).all()


def get_activity_detail(db: Session, current_user: User, activity_id: int):
    activity = db.query(ClubActivity).filter(ClubActivity.id == activity_id).first()
    
    if not activity:
        not_found("Hoạt động không tồn tại")
    club = get_club_or_404(db, activity.club_id)
    
    if not is_club_member(db, club, current_user.id):
        forbidden("Bạn không có quyền xem hoạt động này")
    
    return activity


def update_activity(db: Session,current_user: User,activity_id: int,activity_data: ClubActivityUpdate):
    activity = db.query(ClubActivity).filter(ClubActivity.id == activity_id).first()
    
    if not activity:
        not_found("Hoạt động không tồn tại")
        
    club = get_club_or_404(db, activity.club_id)
    
    is_owner = (club.owner_id == current_user.id)
    is_assignee = (activity.assignee_id == current_user.id)    
    
    update_data = activity_data.model_dump(exclude_unset= True)
    
    if not is_owner:
        if not is_assignee:
            forbidden("Bạn không có quyền sửa hoạt động này")
            
        if any(field != "status" for field in update_data):
            forbidden("ASSIGNEE chỉ được phép cập nhật status")

    if "assignee_id" in update_data and update_data["assignee_id"] is not None:
        new_assignee_id = update_data["assignee_id"]

        if not is_club_member(db, club, new_assignee_id):
            bad_request("Người được giao phải là thành viên câu lạc bộ")

    for field, value in update_data.items():
        if isinstance(value, Enum):
            value = value.value

        setattr(activity,field,value)

    db.commit()
    db.refresh(activity)

    return activity


def delete_activity(db: Session,current_user: User,activity_id: int):
    activity = db.query(ClubActivity).filter(ClubActivity.id == activity_id).first()
    
    if not activity:
        not_found("Hoạt động này không tồn tại")
        
    club = get_club_or_404(db, activity.club_id)
    
    if club.owner_id != current_user.id:
        forbidden("Chỉ OWNER mới được phép xóa hoạt động")
    
    db.delete(activity)
    db.commit()
    
    
def assign_activity(db: Session, current_user: User, activity_id: int, data: ClubActivityAssign):
    activity = db.query(ClubActivity).filter(ClubActivity.id == activity_id).first()
    
    if not activity:
        not_found("Hoạt động không tồn tại")
        
    club = get_club_or_404(db, activity.club_id)
    
    if club.owner_id != current_user.id:
        forbidden("Chỉ OWNER mới được giao việc")
        
    if not is_club_member(db, club, data.assignee_id):
        bad_request("Người được giao phải là thành viên CLB")
        
    activity.assignee_id = data.assignee_id
    
    db.commit()
    db.refresh(activity)
    
    return activity