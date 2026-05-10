from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models.farm import Farm
from ..database import engine

class FarmService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_farm(self, farm_in):
        new_farm = Farm(**farm_in.dict())
        self.db.add(new_farm)
        await self.db.commit()
        await self.db.refresh(new_farm)
        return new_farm

    async def get_farm(self, farm_id: int):
        result = await self.db.execute(select(Farm).where(Farm.id == farm_id))
        return result.scalar_one_or_none()
