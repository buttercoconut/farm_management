from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..models.health import HealthRecordCreate, HealthRecord, HealthRecordOut
from ..services.health_service import HealthService

router = APIRouter()

@router.post("/", response_model=HealthRecordOut, status_code=status.HTTP_201_CREATED)
async def create_health_record(record_in: HealthRecordCreate, db: AsyncSession = Depends(get_db)):
    service = HealthService(db)
    record = await service.create_health_record(record_in)
    return record

@router.get("/{record_id}", response_model=HealthRecordOut)
async def get_health_record(record_id: int, db: AsyncSession = Depends(get_db)):
    service = HealthService(db)
    record = await service.get_health_record(record_id)
    if not record:
        raise HTTPException(status_code=404, detail="Health record not found")
    return record
