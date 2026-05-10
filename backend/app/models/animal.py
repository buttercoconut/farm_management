from pydantic import BaseModel, Field
from datetime import datetime

class AnimalBase(BaseModel):
    name: str = Field(..., example="Bessie")
    species: str = Field(..., example="Cow")
    birth_date: datetime = Field(..., example="2020-04-12T00:00:00Z")
    farm_id: int

class AnimalCreate(AnimalBase):
    pass

class Animal(AnimalBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class AnimalOut(Animal):
    pass
