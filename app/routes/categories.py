from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app import crud, schemas
from app.database import get_db

router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)


@router.post(
    "",
    response_model=schemas.CategoryRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_category(
    category_data: schemas.CategoryCreate,
    db: AsyncSession = Depends(get_db),
):
    existing_category = await crud.get_category_by_name(
        db,
        name=category_data.name,
    )

    if existing_category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category with this name already exists",
        )

    return await crud.create_category(
        db=db,
        name=category_data.name,
    )


@router.get(
    "",
    response_model=list[schemas.CategoryRead],
)
async def read_categories(db: AsyncSession = Depends(get_db)):
    return await crud.get_categories(db)


@router.get(
    "/{category_id}",
    response_model=schemas.CategoryRead,
)
async def read_category(
    category_id: int,
    db: AsyncSession = Depends(get_db),
):
    category = await crud.get_category(db, category_id=category_id)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )

    return category


@router.delete(
    "/{category_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_category(
    category_id: int,
    db: AsyncSession = Depends(get_db),
):
    deleted = await crud.delete_category(db, category_id=category_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )

    return None