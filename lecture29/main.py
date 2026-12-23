from fastapi import FastAPI

from lecture29.routers.users import router as users_router

app = FastAPI()
app.include_router(users_router)