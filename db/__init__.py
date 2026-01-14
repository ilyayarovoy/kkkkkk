import asyncio
from db.session import engine
from db.base import Base

# ❗ ВАЖНО: импорт моделей

from models import order
from models import support
from models import products   # ← ВОТ ЭТО ОБЯЗАТЕЛЬНО


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

if __name__ == "__main__":
    asyncio.run(init_db())
