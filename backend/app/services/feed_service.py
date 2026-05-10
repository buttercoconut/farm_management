from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models.feed import Feed

class FeedService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_feed(self, feed_in):
        new_feed = Feed(**feed_in.dict())
        self.db.add(new_feed)
        await self.db.commit()
        await self.db.refresh(new_feed)
        return new_feed

    async def get_feed(self, feed_id: int):
        result = await self.db.execute(select(Feed).where(Feed.id == feed_id))
        return result.scalar_one_or_none()
