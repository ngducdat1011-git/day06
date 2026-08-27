from pydantic import BaseModel, ConfigDict, Field


class ClubBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None


class ClubCreate(ClubBase):
    pass


class ClubUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None


class ClubResponse(ClubBase):
    id: int
    name: str
    description: str | None
    owner_id: int


    model_config = ConfigDict(
        from_attributes=True
    )