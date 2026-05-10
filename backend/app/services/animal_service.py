from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models.animal import Animal

class AnimalService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_animal(self, animal_in):
        new_animal = Animal(**animal_in.dict())
        self.db.add(new_animal)
        await self.db.commit()
        await self.db.refresh(new_animal)
        return new_animal

    async def get_animal(self, animal_id: int):
        result = await self.db.execute(select(Animal).where(Animal.id == animal_id))
        return result.scalar_one_or_none()
