from db.database import Base
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship

class ClubActivity(Base):
    __tablename__ = "club_activities"

    id = Column(Integer, primary_key=True, index=True)
    club_id = Column(Integer, ForeignKey("clubs.id"),nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    assignee_id = Column(Integer,ForeignKey("users.id"),nullable=True)
    status = Column(String(20), nullable=False)
    priority = Column(String(20), nullable=False)
    due_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    club = relationship("Club", back_populates="activities")
    assignee = relationship("User", back_populates="assigned_activities")
    
    
""" 
                    ┌─────────────┐
                    │    users    │
                    │─────────────│
                    │ id          │
                    │ email       │
                    │ full_name   │
                    └──────┬──────┘
                           │
              ┌────────────┼─────────────┐
              │            │             │
           owner_id      user_id     assignee_id
              │            │             │
              ▼            ▼             ▼
        ┌──────────┐  ┌─────────────┐  ┌─────────────────┐
        │  clubs   │  │club_members │  │club_activities │
        │──────────│  │─────────────│  │─────────────────│
        │ id       │  │ club_id     │  │ id              │
        │ name     │  │ user_id     │  │ club_id         │
        │ owner_id │  │ role        │  │ assignee_id     │
        └────┬─────┘  └─────────────┘  └─────────────────┘
             │
             │ club_id
             ▼
        club_activities


"""