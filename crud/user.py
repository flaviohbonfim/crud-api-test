import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
from models.user import User
from schemas.user import UserCreate, UserUpdate

async def get_user(db: AsyncSession, user_id: uuid.UUID):
    result = await db.execute(select(User).where(User.id == user_id))
    return result.scalar_one_or_none()

async def get_users(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(select(User).offset(skip).limit(limit))
    return result.scalars().all()

async def get_user_by_email(db: AsyncSession, email: str):
    result = await db.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none()

async def create_user(db: AsyncSession, user_in: UserCreate):
    # In a real app, hash the password here
    db_user = User(
        name=user_in.name,
        email=user_in.email,
        hashed_password=f"hashed_{user_in.password}", 
        is_active=user_in.is_active
    )
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

async def update_user(db: AsyncSession, user_id: uuid.UUID, user_in: UserUpdate):
    current_user = await get_user(db, user_id)
    if not current_user:
        return None
    
    update_data = user_in.model_dump(exclude_unset=True)
    if "password" in update_data:
        update_data["hashed_password"] = f"hashed_{update_data.pop('password')}"
        
    await db.execute(
        update(User).where(User.id == user_id).values(**update_data)
    )
    await db.commit()
    await db.refresh(current_user)
    return current_user

async def delete_user(db: AsyncSession, user_id: uuid.UUID):
    user = await get_user(db, user_id)
    if user:
        await db.execute(delete(User).where(User.id == user_id))
        await db.commit()
        return True
    return False
