from sqlalchemy import Column, String, Integer
from sqlalchemy.ext.asyncio import create_async_engine
from pathlib import Path
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import sessionmaker

import asyncio



BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_URL = f"sqlite+aiosqlite:///{BASE_DIR}/db.database2"

engine = create_async_engine(
    DATABASE_URL, echo=True
)

class Base(DeclarativeBase):
    pass


AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(60))


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

