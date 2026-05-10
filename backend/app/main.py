from fastapi import FastAPI
from .api import farm, animal, feed, health

app = FastAPI(title="Farm Management API")

app.include_router(farm.router, prefix="/farm", tags=["farm"])
app.include_router(animal.router, prefix="/animal", tags=["animal"])
app.include_router(feed.router, prefix="/feed", tags=["feed"])
app.include_router(health.router, prefix="/health", tags=["health"])

# Root endpoint
@app.get("/")
async def read_root():
    return {"message": "Welcome to the Farm Management API"}
