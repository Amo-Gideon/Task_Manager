from pydantic import BaseModel, Field

class TaskCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)

class TaskUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    completed: bool | None = None
    description: str | None = Field(default=None, max_length=500)

class UserCreate(BaseModel):
    email: str
    password: str = Field(min_length=8)

class UserLogin(BaseModel):
    email: str
    password: str