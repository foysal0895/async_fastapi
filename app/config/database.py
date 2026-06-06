from sqlalchemy.orm import declarative_base
from sqlalchemy.ext.asyncio import AsyncSession,async_sessionmaker,create_async_engine

DATABASE_URL="postgresql+asyncpg://postgres:foysal512003@localhost/crud_db"

Base=declarative_base()

engine=create_async_engine(DATABASE_URL)
AsyncSessionLocal=async_sessionmaker(engine,class_=AsyncSession,expire_on_commit=False)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
