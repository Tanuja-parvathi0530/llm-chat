from sqlalchemy import BigInteger, Column, DateTime, Enum, ForeignKey, Text, func
from sqlalchemy.dialects.mysql import LONGTEXT

from app.core.database import Base


class History(Base):
    __tablename__ = "history"

    h_id = Column(BigInteger, primary_key=True, autoincrement=True)
    question = Column(Text, nullable=False)
    llm_response = Column(LONGTEXT)
    create_date = Column(DateTime, server_default=func.now())
    updated_date = Column(DateTime, server_default=func.now(), onupdate=func.now())
    status = Column(Enum("Active", "Inactive"), nullable=False, default="Active")
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
