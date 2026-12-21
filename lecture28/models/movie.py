from sqlalchemy import Boolean, Column, Integer, String

from lecture28.core.database import Base


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    director = Column(String, nullable=False)
    release_year = Column(Integer, nullable=True)
    duration_minutes = Column(Integer, nullable=False)
    is_deleted = Column(Boolean, nullable=False, default=False)