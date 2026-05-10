from pydantic import BaseModel, Field
from datetime import datetime

class HealthRecordBase(BaseModel):
    animal_id: int
    temperature: float = Field(..., example=38.5)
    heart_rate: int = Field(..., example=80)
    notes: str = Field(..., example="Normal")
    recorded_at: datetime = Field(..., example="2024-05-01T08:30:00Z")

class HealthRecordCreate(HealthRecordBase):
    pass

class HealthRecord(HealthRecordBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class HealthRecordOut(HealthRecord):
    pass
