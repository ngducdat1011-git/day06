from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ClubMemberBase(BaseModel):
    role: str


class ClubMemberCreate(ClubMemberBase):
    club_id: int
    user_id: int


class ClubMemberUpdate(BaseModel):
    role: str | None = None


class ClubMemberResponse(ClubMemberBase):
    club_id: int
    user_id: int
    joined_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )