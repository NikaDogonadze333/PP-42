from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from lecture28.models.movie import Movie


class MovieRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> list[Movie]:
        stmt = select(Movie).where(Movie.is_deleted.is_(False)).order_by(Movie.id)
        return list(self.db.scalars(stmt).all())

    def get_by_id(self, movie_id: int) -> Optional[Movie]:
        stmt = select(Movie).where(Movie.id == movie_id, Movie.is_deleted.is_(False))
        return self.db.scalar(stmt)

    def create(self, movie: Movie) -> Movie:
        self.db.add(movie)
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def update(self, movie: Movie) -> Movie:
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def soft_delete(self, movie: Movie) -> Movie:
        movie.is_deleted = True
        self.db.commit()
        self.db.refresh(movie)
        return movie