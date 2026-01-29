from  sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from database.models import Base, User

engine = create_async_engine('sqlite+aiosqlite:///./database.db')
async_session =  async_sessionmaker(engine)

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
