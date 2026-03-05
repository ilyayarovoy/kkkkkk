from fastapi_app.app.db.session import engine
from fastapi_app.app.db.base import Base

from fastapi_app.app.models.users import User

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
