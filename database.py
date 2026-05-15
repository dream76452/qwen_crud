from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from models import Base
engine=create_async_engine("sqlite+aiosqlite:///item.db")
async_session=async_sessionmaker(bind=engine,class_=AsyncSession)
async def get_db():
    async with async_session() as session:
        yield session
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
