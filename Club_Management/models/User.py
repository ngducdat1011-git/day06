from db.database import Base
from sqlalchemy import Column, String, Integer, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(50), nullable=False)
    role = Column(String(25), default="USER")
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    
    owned_clubs = relationship("Club", back_populates="owner")
    club_members = relationship("ClubMember", back_populates="user")
    assigned_activities = relationship("ClubActivity", back_populates="assignee")
