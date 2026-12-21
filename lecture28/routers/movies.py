from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from lecture28.core.database import get_db
from lecture28.schemas.movie import MovieCreate, MovieListResponse, MovieResponse, MovieUpdate
from lecture28.services.movie_service import MovieService

router = APIRouter(prefix="/movies", tags=["Movies"])


@router.get("", response_model=MovieListResponse)
def get_movies(db: Session = Depends(get_db)):
    movies = MovieService(db).list_movies()
    return {"movies": movies}


@router.get("/{movie_id}", response_model=MovieResponse)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    return MovieService(db).get_movie(movie_id)


@router.post("", response_model=MovieResponse, status_code=status.HTTP_201_CREATED)
def create_movie(payload: MovieCreate, db: Session = Depends(get_db)):
    return MovieService(db).create_movie(payload)


@router.patch("/{movie_id}", response_model=MovieResponse)
def update_movie(movie_id: int, payload: MovieUpdate, db: Session = Depends(get_db)):
    return MovieService(db).update_movie(movie_id, payload)


@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    MovieService(db).delete_movie(movie_id)