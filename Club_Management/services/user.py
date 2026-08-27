from sqlalchemy.orm import Session

from models import User
from core.exceptions import forbidden

def get_users(
    db: Session,
    name: str | None,
    email: str | None,
    is_active: bool | None
):
    query = db.query(User)
    
    if name:
        query = query.filter(User.full_name.contains(name))
    if email:
        query = query.filter(User.email.contains(email))
    if is_active is not None:
        query = query.filter(User.is_active == is_active)
        
    return query.all()