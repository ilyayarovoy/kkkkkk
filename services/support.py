from db.session import SessionLocal
from repositories.support import SupportRepository

class SupportService:

    @staticmethod
    async def create_support(
        support_text: str,
    ):
        async with SessionLocal() as session:
            return await SupportRepository.create(
                session=session,
                text_support=support_text
            )