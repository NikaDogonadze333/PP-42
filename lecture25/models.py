from sqlalchemy import create_engine, String, Boolean, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker

DATABASE_URL = "postgresql+psycopg2://postgres:Dreamsdemon@localhost:5432/library_db"

engine = create_engine(DATABASE_URL)


class Base(DeclarativeBase):
    pass


class Reader(Base):
    __tablename__ = "readers"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(120), nullable=False)
    email: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)

    books: Mapped[list["Book"]] = relationship(back_populates="borrowed_by")

    def __repr__(self):
        return f"<Reader(id={self.id}, full_name='{self.full_name}')>"


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(150), nullable=False)
    author: Mapped[str] = mapped_column(String(100), nullable=False)
    published_year: Mapped[int] = mapped_column(nullable=True)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True)

    page_count: Mapped[int] = mapped_column(nullable=True)
    isbn: Mapped[str] = mapped_column(String(20), nullable=True, unique=True)

    borrowed_by_id: Mapped[int | None] = mapped_column(ForeignKey("readers.id"), nullable=True)
    borrowed_by: Mapped["Reader | None"] = relationship(back_populates="books")

    def __repr__(self):
        return f"<Book(id={self.id}, title='{self.title}', isbn='{self.isbn}', available={self.is_available})>"


SessionLocal = sessionmaker(bind=engine)