from fastapi import FastAPI, status, HTTPException
from task_manager.manager import TaskManager
from pydantic import BaseModel, Field
from contextlib import asynccontextmanager
from database import initialize_database

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield

app = FastAPI(lifespan=lifespan)

class TaskCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)

class TaskUpdate(BaseModel):
    completed: bool

@app.get("/")
def home():
    return {"message": "Welcome to my first API"}


@app.get("/tasks")
def get_tasks(completed: bool | None = None):
    manager = TaskManager()
    tasks = manager.get_tasks()

    if completed is not None:
        tasks =[
            task for task in tasks
            if task.completed == completed
        ]

    return [
        {
            "task_id": task.task_id,
            "name": task.name,
            "completed": task.completed
        }
        for task in tasks
    ]


@app.post("/tasks", status_code = status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    manager = TaskManager()

    task_id = manager.add_task(task.name)

    return {
        "message": "Task created successfully",
        "task_id": task_id,
        "name": task.name
    }

@app.put("/tasks/{task_id}")
def update_task(task_id: int, update: TaskUpdate):
    manager = TaskManager()

    check = manager.update_task(task_id, update.completed)

    if not check:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    tasks = manager.get_tasks()
    task = next(task for task in tasks if task.task_id == task_id)

    return {
        "message": "Task updated successfully",
        "task_id": task.task_id,
        "name": task.name,
        "completed": task.completed
    }

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    manager = TaskManager()

    check = manager.delete_task(task_id)

    if not check:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task deleted successfully",
        "task_id": task_id
    }