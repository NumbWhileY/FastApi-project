from sqlalchemy.ext.asyncio import AsyncSession
from database.models import User
from database.db import async_session
from sqlalchemy import select, update, delete

class UserRepo:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create_user(self, user:User) -> User:
        session = self.session()
        session.add(user)
        try:
            await session.commit()
            await session.refresh(user)
        except Exception as e:
            await session.rollback()
        return user

    async def get_all_users(self):
        session = self.session()
        stmt = select(User)
        result = await session.execute(stmt)
        return result.scalars().all()


    async def get_user_by_id(self, id: int) -> User | None:
        session = self.session()
        stmt = select(User).where(User.id == id)
        result = await session.execute(stmt)
        return result.scalar_one_or_none()


    async def update_user(self, id, **kwargs) -> User | None:
        session = self.session()
        if not kwargs:
            return
        stmt = update(User).where(User.id == id).values(**kwargs)
        try:
            await session.execute(stmt)
            await session.commit()
            await session.refresh(User)
        except Exception as e:
            await session.rollback()


    async def delete_user(self, id):
        session = self.session()
        stmt_select = select(User).where(User.id == id)
        result = await session.execute(stmt_select)
        user = result.scalar_one_or_none()
            
        if user is None:
            return None 
        
        user_data = {
            "username" : user.username,
            "password" : user.password
        }
        stmt_delete = delete(User).where(User.id == id)
        await session.execute(stmt_delete)
        await session.commit()
            
        return user_data