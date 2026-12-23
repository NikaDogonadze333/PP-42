from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from lecture29.core.database import get_db
from lecture29.schemas.user import UserCreateSchema, UserResponseSchema
from lecture29.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
async def create_user(data: UserCreateSchema, db: AsyncSession = Depends(get_db)):
    return await UserService(db).create_user(data)