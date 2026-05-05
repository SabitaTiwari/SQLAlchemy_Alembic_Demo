from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import (AsyncSession, async_sessionmaker,create_async_engine, )
from sqlalchemy.orm import DeclarativeBase


DATABASE_URL = "sqlite+aiosqlite:///./task_demo.db"


engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False}
)


AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass


async def get_db() -> AsyncGenerator[AsyncSession,None]:
    async with AsyncSessionLocal() as db:
        yield db
    