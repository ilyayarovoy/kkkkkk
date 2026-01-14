from sqlalchemy.orm import Mapped, mapped_column
from db.base import Base

class Support(Base):
    __tablename__ = 'support'

    id: Mapped[int] = mapped_column(primary_key=True)
    text_support: Mapped[str]