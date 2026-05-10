from pydantic import BaseModel, Field
from datetime import datetime

class FarmBase(BaseModel):
    name: str = Field(..., example="Sunny Farm")
    location: str = Field(..., example="Seoul")
    size: float = Field(..., example=120.5)

class FarmCreate(FarmBase):
    pass

class Farm(FarmBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class FarmOut(Farm):
    pass
