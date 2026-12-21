from fastapi import FastAPI

from lecture28.core.database import Base, engine
from lecture28.models import movie as _movie_model  # noqa: F401
from lecture28.routers.movies import router as movies_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Movie Catalog API")
app.include_router(movies_router)