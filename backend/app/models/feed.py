from pydantic import BaseModel, Field
from datetime import datetime

class FeedBase(BaseModel):
    name: str = Field(..., example="Corn")
    quantity: float = Field(..., example=50.0)
    unit: str = Field(..., example="kg")
    animal_id: int

class FeedCreate(FeedBase):
    pass

class Feed(FeedBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class FeedOut(Feed):
    pass
