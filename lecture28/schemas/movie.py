from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class MovieCreate(BaseModel):
    title: str = Field(..., min_length=1)
    director: str = Field(..., min_length=1)
    release_year: Optional[int] = None
    duration_minutes: int = Field(..., gt=0)


class MovieUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    director: Optional[str] = Field(default=None, min_length=1)
    release_year: Optional[int] = None
    duration_minutes: Optional[int] = Field(default=None, gt=0)


class MovieResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    director: str
    release_year: Optional[int]
    duration_minutes: int
    is_deleted: bool


class MovieListResponse(BaseModel):
    movies: list[MovieResponse]