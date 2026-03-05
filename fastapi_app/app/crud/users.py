from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, FastAPI
import asyncio

from fastapi_app.app.db.session import get_db
from fastapi_app.app.models.users import User



async def create_user(
    name: str,
    database: AsyncSession,
):
    user = User(name=name)
    database.add(user)
    await database.commit()
    await database.refresh(user)  # чтобы получить id
    return user

