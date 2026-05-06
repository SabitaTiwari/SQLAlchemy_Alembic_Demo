from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Task, User, Category


async def create_user(db: AsyncSession, name: str, email: str, phone_number: str | None = None) -> User:
    user = User(name=name, email=email, phone_number=phone_number )

    db.add(user)
    await db.commit()
    await db.refresh(user)

    return user


async def get_user(db: AsyncSession, user_id: int) -> User | None:
    return await db.get(User, user_id)


async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    result = await db.execute(statement)

    return result.scalar_one_or_none()


async def get_users(db: AsyncSession) -> list[User]:
    statement = select(User)
    result = await db.execute(statement)
    return list(result.scalars().all())

async def delete_user(db: AsyncSession, user_id: int) -> bool:
    user = await db.get(User, user_id)

    if user is None:
        return False

    await db.delete(user)
    await db.commit()

    return True


async def create_task(
    db: AsyncSession,
    title: str,
    description: str | None,
    user_id: int,
    category_id: int,
) -> Task:
    task = Task(
        title=title,
        description=description,
        user_id=user_id,
        category_id=category_id,
    )

    db.add(task)
    await db.commit()
    await db.refresh(task)

    return task


async def get_task(db: AsyncSession, task_id: int) -> Task | None:
    return await db.get(Task, task_id)


async def get_tasks(db: AsyncSession) -> list[Task]:
    statement = select(Task)
    
    result = await db.execute(statement)

    return list(result.scalars().all())


async def get_tasks_by_user(db: AsyncSession, user_id: int) -> list[Task]:
    statement = select(Task).where(Task.user_id == user_id)
    result = await db.execute(statement)
    return list(result.scalars().all())


async def update_task_status(
    db: AsyncSession,
    task_id: int,
    is_completed: bool
) -> Task | None:
    task = await db.get(Task, task_id)

    if task is None:
        return None

    task.is_completed = is_completed

    await db.commit()
    await db.refresh(task)

    return task


async def delete_task(db: AsyncSession, task_id: int) -> bool:
    task = await db.get(Task, task_id)

    if task is None:
        return False

    await db.delete(task)
    await db.commit()

    return True

async def create_category(
    db: AsyncSession,
    name: str,
) ->Category:
    category = Category(name=name)
    
    db.add(category)
    await db.commit()
    await db.refresh(category)
    
    return category

async def get_category(db: AsyncSession, category_id: int) -> Category | None:
    return await db.get(Category, category_id)

async def get_category_by_name(db: AsyncSession, name: str) -> Category | None:
    statement = select(Category).where(Category.name == name)

    result = await db.execute(statement)

    return result.scalar_one_or_none()


async def get_categories(db: AsyncSession) -> list[Category]:
    statement = select(Category)

    result = await db.execute(statement)

    return list(result.scalars().all())


async def delete_category(db: AsyncSession, category_id: int) -> bool:
    category = await db.get(Category, category_id)

    if category is None:
        return False

    await db.delete(category)
    await db.commit()
    
    return True
    