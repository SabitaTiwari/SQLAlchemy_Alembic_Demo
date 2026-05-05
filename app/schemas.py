from typing import Optional

from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):
    name: str
    email: str
    phone_number: Optional[str] =None

class UserRead(BaseModel):
    id: int
    name: str
    email: str
    phone_number: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    user_id: int


class TaskUpdate(BaseModel):
    is_completed: bool


class TaskRead(BaseModel):
    id: int
    title: str
    description: Optional[str]
    is_completed: bool
    user_id: int

    model_config = ConfigDict(from_attributes=True)