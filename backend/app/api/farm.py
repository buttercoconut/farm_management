from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..models.farm import FarmCreate, Farm, FarmOut
from ..services.farm_service import FarmService

router = APIRouter()

@router.post("/", response_model=FarmOut, status_code=status.HTTP_201_CREATED)
async def create_farm(farm_in: FarmCreate, db: AsyncSession = Depends(get_db)):
    service = FarmService(db)
    farm = await service.create_farm(farm_in)
    return farm

@router.get("/{farm_id}", response_model=FarmOut)
async def get_farm(farm_id: int, db: AsyncSession = Depends(get_db)):
    service = FarmService(db)
    farm = await service.get_farm(farm_id)
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
    return farm
