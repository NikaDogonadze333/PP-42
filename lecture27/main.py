from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from lecture27.database import Base, SessionLocal, engine, get_db
from lecture27.models import Book
from lecture27.schema import BookListResponse, BookModel

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Book Catalog API")


def seed_books() -> None:
    with SessionLocal() as session:
        existing = session.scalar(select(Book.id).limit(1))
        if existing is None:
            sample_books = [
                Book(title="Clean Code", author="Robert C. Martin", pages=464, is_available=True),
                Book(title="Fluent Python", author="Luciano Ramalho", pages=1012, is_available=True),
                Book(title="Designing Data-Intensive Applications", author="Martin Kleppmann", pages=616, is_available=False),
                Book(title="The Pragmatic Programmer", author="Andrew Hunt", pages=352, is_available=True),
            ]
            session.add_all(sample_books)
            session.commit()


seed_books()


@app.get("/books", response_model=BookListResponse)
def get_books(
    available: Optional[bool] = Query(default=None),
    db: Session = Depends(get_db),
):
    stmt = select(Book).order_by(Book.id)
    if available is not None:
        stmt = stmt.where(Book.is_available == available)
    books = db.scalars(stmt).all()
    return {"books": books}


@app.get("/books/{book_id}", response_model=BookModel)
def get_book_details(book_id: int, db: Session = Depends(get_db)):
    stmt = select(Book).where(Book.id == book_id)
    book = db.scalar(stmt)
    if book is None:
        raise HTTPException(status_code=404, detail=f"Book with ID '{book_id}' not found.")
    return book