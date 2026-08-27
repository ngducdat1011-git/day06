from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Literal

StatusEnum = Literal["TODO", "IN_PROGRESS", "DONE"]
PriorityEnum = Literal["LOW", "MEDIUM", "HIGH"]


class ClubActivityBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = None
    assignee_id: int | None = None
    status: StatusEnum = "TODO"
    priority: PriorityEnum = "MEDIUM"
    due_date: datetime | None = None


class ClubActivityCreate(ClubActivityBase):
    pass


class ClubActivityUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None
    assignee_id: int | None = None
    status: StatusEnum | None = None
    priority: PriorityEnum | None = None
    due_date: datetime | None = None


class ClubActivityResponse(ClubActivityBase):
    id: int
    club_id: int
    created_at: datetime
    
    model_config = ConfigDict(
        from_attributes=True
    )
    
class ClubActivityAssign(BaseModel):
    assignee_id: int

