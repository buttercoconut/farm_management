from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..models.animal import AnimalCreate, Animal, AnimalOut
from ..services.animal_service import AnimalService

router = APIRouter()

@router.post("/", response_model=AnimalOut, status_code=status.HTTP_201_CREATED)
async def create_animal(animal_in: AnimalCreate, db: AsyncSession = Depends(get_db)):
    service = AnimalService(db)
    animal = await service.create_animal(animal_in)
    return animal

@router.get("/{animal_id}", response_model=AnimalOut)
async def get_animal(animal_id: int, db: AsyncSession = Depends(get_db)):
    service = AnimalService(db)
    animal = await service.get_animal(animal_id)
    if not animal:
        raise HTTPException(status_code=404, detail="Animal not found")
    return animal
