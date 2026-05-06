from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app import crud, schemas
from app.database import get_db


router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.post(
    "",
    response_model=schemas.TaskRead,
    status_code=status.HTTP_201_CREATED
)
async def create_task(
    task_data: schemas.TaskCreate,
    db: AsyncSession = Depends(get_db)
):
    user = await crud.get_user(db, user_id=task_data.user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
            
    category = await crud.get_category(db, category_id=task_data.category_id)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )

    return await crud.create_task(
        db=db,
        title=task_data.title,
        description=task_data.description,
        user_id=task_data.user_id,
        category_id=task_data.category_id,
    )


@router.get(
    "",
    response_model=list[schemas.TaskRead]
)
async def read_tasks(db: AsyncSession = Depends(get_db)):
    return await crud.get_tasks(db)


@router.get(
    "/{task_id}",
    response_model=schemas.TaskRead
)
async def read_task(
    task_id: int,
    db: AsyncSession = Depends(get_db)
):
    task = await crud.get_task(db, task_id=task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task


@router.patch(
    "/{task_id}",
    response_model=schemas.TaskRead
)
async def update_task_status(
    task_id: int,
    task_data: schemas.TaskUpdate,
    db: AsyncSession = Depends(get_db)
):
    task = await crud.update_task_status(
        db=db,
        task_id=task_id,
        is_completed=task_data.is_completed
    )

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task


@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_task(
    task_id: int,
    db: AsyncSession = Depends(get_db)
):
    deleted = await crud.delete_task(db, task_id=task_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return None