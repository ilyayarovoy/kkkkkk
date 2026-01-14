from sqlalchemy.ext.asyncio import AsyncSession
from models.support import Support


class SupportRepository:

    @staticmethod
    async def create(
            session: AsyncSession,
            text_support: str
    ):
        support = Support(
            text_support=text_support
        )

        session.add(support)
        await session.commit()
        return support