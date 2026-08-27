from db.database import Base
from sqlalchemy import Column, String, Integer, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

class ClubMember(Base):
    __tablename__ = "club_members"

    role = Column(String(25), default="USER", nullable=False)
    joined_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    
    club_id = Column(Integer, ForeignKey("clubs.id"), primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    
    user = relationship("User", back_populates="club_members")
    club = relationship("Club",back_populates="members")