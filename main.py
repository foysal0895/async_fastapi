from fastapi import FastAPI
import uvicorn
from app.routers.users import router as users_router
from app.config.database import engine,Base
from app.model.models import User


async def lifespan(app:FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield
    await engine.dispose()



app=FastAPI(lifespan=lifespan)
app.include_router(users_router)
