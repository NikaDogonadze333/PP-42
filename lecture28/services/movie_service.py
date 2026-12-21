from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from lecture28.models.movie import Movie
from lecture28.repositories.movie_repo import MovieRepository
from lecture28.schemas.movie import MovieCreate, MovieUpdate


class MovieService:
    def __init__(self, db: Session):
        self.repo = MovieRepository(db)

    def list_movies(self) -> list[Movie]:
        return self.repo.get_all()

    def get_movie(self, movie_id: int) -> Movie:
        movie = self.repo.get_by_id(movie_id)
        if movie is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Movie with ID '{movie_id}' not found.",
            )
        return movie

    def create_movie(self, payload: MovieCreate) -> Movie:
        movie = Movie(
            title=payload.title,
            director=payload.director,
            release_year=payload.release_year,
            duration_minutes=payload.duration_minutes,
            is_deleted=False,
        )
        return self.repo.create(movie)

    def update_movie(self, movie_id: int, payload: MovieUpdate) -> Movie:
        movie = self.get_movie(movie_id)
        data = payload.model_dump(exclude_unset=True)
        for field, value in data.items():
            setattr(movie, field, value)
        return self.repo.update(movie)

    def delete_movie(self, movie_id: int) -> None:
        movie = self.get_movie(movie_id)
        self.repo.soft_delete(movie)