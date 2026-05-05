from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app import crud, schemas
from app.database import get_db


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post(
    "",
    response_model=schemas.UserRead,
    status_code=status.HTTP_201_CREATED
)
async def create_user(
    user_data: schemas.UserCreate,
    db: AsyncSession = Depends(get_db)
):
    existing_user = await crud.get_user_by_email(db, email=user_data.email)

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists"
        )

    return await crud.create_user(
        db=db,
        name=user_data.name,
        email=user_data.email,
        phone_number=user_data.phone_number
    )


@router.get(
    "",
    response_model=list[schemas.UserRead]
)
async def read_users(db: AsyncSession = Depends(get_db)):
    return await crud.get_users(db)


@router.get(
    "/{user_id}",
    response_model=schemas.UserRead
)
async def read_user(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    user = await crud.get_user(db, user_id=user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user
@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_user(
    user_id: int,
    db: AsyncSession = Depends(get_db),
):
    deleted = await crud.delete_user(db, user_id=user_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return None

@router.get(
    "/{user_id}/tasks",
    response_model=list[schemas.TaskRead]
)
async def read_tasks_by_user(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    user = await crud.get_user(db, user_id=user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return await crud.get_tasks_by_user(db, user_id=user_id)