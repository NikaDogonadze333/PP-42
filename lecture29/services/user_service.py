from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from lecture29.core.security import hash_password
from lecture29.models.user import User
from lecture29.repositories.user_repo import UserRepository
from lecture29.schemas.user import UserCreateSchema


class UserService:
    def __init__(self, db: AsyncSession):
        self.repo = UserRepository(db)

    async def create_user(self, data: UserCreateSchema) -> User:
        existing_user = await self.repo.get_by_email(data.email)
        if existing_user is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists.",
            )

        user = User(
            email=data.email,
            hash_password=hash_password(data.password),
            is_active=True,
        )
        return await self.repo.create(user)