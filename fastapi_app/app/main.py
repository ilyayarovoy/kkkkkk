from fastapi_app.app.db.init_bd import init_db
from fastapi_app.app.db.session import AsyncSessionLocal
from fastapi_app.app.crud.users import create_user
import asyncio
async def on_startup():
    await init_db()



async def main():
    async with AsyncSessionLocal() as session:
        user = await create_user("admin2", session)
        print(user.id, user.name)

asyncio.run(main())