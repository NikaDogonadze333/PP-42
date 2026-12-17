from sqlalchemy import Boolean, Column, Integer, String

from lecture27.database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    pages = Column(Integer, nullable=False)
    is_available = Column(Boolean, nullable=False, default=True)