from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models.health import HealthRecord

class HealthService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_health_record(self, record_in):
        new_record = HealthRecord(**record_in.dict())
        self.db.add(new_record)
        await self.db.commit()
        await self.db.refresh(new_record)
        return new_record

    async def get_health_record(self, record_id: int):
        result = await self.db.execute(select(HealthRecord).where(HealthRecord.id == record_id))
        return result.scalar_one_or_none()
