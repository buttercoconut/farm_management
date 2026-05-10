from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..models.feed import FeedCreate, Feed, FeedOut
from ..services.feed_service import FeedService

router = APIRouter()

@router.post("/", response_model=FeedOut, status_code=status.HTTP_201_CREATED)
async def create_feed(feed_in: FeedCreate, db: AsyncSession = Depends(get_db)):
    service = FeedService(db)
    feed = await service.create_feed(feed_in)
    return feed

@router.get("/{feed_id}", response_model=FeedOut)
async def get_feed(feed_id: int, db: AsyncSession = Depends(get_db)):
    service = FeedService(db)
    feed = await service.get_feed(feed_id)
    if not feed:
        raise HTTPException(status_code=404, detail="Feed not found")
    return feed
