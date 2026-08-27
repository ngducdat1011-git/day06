from sqlalchemy.orm import Session
from sqlalchemy import or_
from core.exceptions import not_found, bad_request, forbidden, conflict
from models import Club, User
from models.ClubMember import ClubMember
from models.Activity import ClubActivity


def get_club_or_404(db: Session, club_id: int) -> Club:
    club = db.query(Club).filter(Club.id == club_id).first()
    if not club:
        not_found("Câu lạc bộ không tồn tại")
    return club


def is_club_member(db: Session, club: Club, user_id: int) -> bool:
    if club.owner_id == user_id:
        return True
    member = db.query(ClubMember).filter(
        ClubMember.club_id == club.id, ClubMember.user_id == user_id
    ).first()
    return member is not None



def create_club(db: Session, current_user: User, name: str, description: str | None):
    new_club = Club(name=name, description=description, owner_id=current_user.id)
    db.add(new_club)
    db.commit()
    db.refresh(new_club)

    db.add(ClubMember(club_id=new_club.id, user_id=current_user.id, role="OWNER"))
    db.commit()
    return new_club


def get_clubs(db: Session, current_user: User, search: str | None):
    query = db.query(Club).outerjoin(ClubMember, Club.id == ClubMember.club_id).filter(
        or_(Club.owner_id == current_user.id, ClubMember.user_id == current_user.id)
    )
    if search:
        query = query.filter(Club.name.ilike(f"%{search}%"))
    return query.distinct().all()


def get_club_detail(db: Session, current_user: User, club_id: int):
    club = get_club_or_404(db, club_id)
    if not is_club_member(db, club, current_user.id):
        forbidden("Chỉ thành viên câu lạc bộ mới được xem")
    return club


def update_club(db: Session, current_user: User, club_id: int, name: str, description: str | None):
    club = get_club_or_404(db, club_id)
    if club.owner_id != current_user.id:
       forbidden("Chỉ OWNER mới được sửa câu lạc bộ")
       
    club.name = name
    club.description = description
    db.commit()
    db.refresh(club)
    return club


def patch_club(db: Session, current_user: User, club_id: int, update_data: dict):
    club = get_club_or_404(db, club_id)
    if club.owner_id != current_user.id:
        forbidden("Chỉ OWNER mới được sửa câu lạc bộ")

    for key, value in update_data.items():
        setattr(club, key, value)
    db.commit()
    db.refresh(club)
    return club


def delete_club(db: Session, current_user: User, club_id: int):
    club = get_club_or_404(db, club_id)
    if club.owner_id != current_user.id:
        forbidden("Chỉ OWNER mới được xóa câu lạc bộ")

    db.query(ClubActivity).filter(ClubActivity.club_id == club_id).delete()
    db.query(ClubMember).filter(ClubMember.club_id == club_id).delete()
    db.delete(club)
    db.commit()


def get_club_members(db: Session, current_user: User, club_id: int):

    club = get_club_or_404(db, club_id)

    if not is_club_member(db, club, current_user.id):
        forbidden("Chỉ OWNER mới được xóa câu lạc bộ")

    return db.query(ClubMember).filter(
        ClubMember.club_id == club_id
    ).all()
    

    
def add_club_member(db: Session, current_user: User, club_id: int, user_id: int):
    club = get_club_or_404(db, club_id)
    if club.owner_id != current_user.id:
        forbidden("Chỉ OWNER mới được thêm thành viên")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        not_found("User không tồn tại")

    existing_member = db.query(ClubMember).filter(
        ClubMember.club_id == club_id, ClubMember.user_id == user_id
    ).first()
    if existing_member:
        conflict("User đã là thành viên của câu lạc bộ")

    new_member = ClubMember(club_id=club_id, user_id=user_id, role="USER")
    db.add(new_member)
    db.commit()
    db.refresh(new_member)
    return new_member


def remove_club_member(db: Session, current_user: User, club_id: int, user_id: int):
    club = get_club_or_404(db, club_id)
    if club.owner_id != current_user.id:
        forbidden("Chỉ OWNER mới được xóa thành viên")

    member = db.query(ClubMember).filter(
        ClubMember.club_id == club_id, ClubMember.user_id == user_id
    ).first()
    if not member:
        not_found("Thành viên không tồn tại trong câu lạc bộ")

    if member.role == "OWNER":
        owner_count = db.query(ClubMember).filter(
            ClubMember.club_id == club_id, ClubMember.role == "OWNER"
        ).count()
        if owner_count <= 1:
            bad_request("Không thể xóa OWNER cuối cùng của câu lạc bộ")

    db.delete(member)
    db.commit()


