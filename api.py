from fastapi import FastAPI, status, HTTPException
from task_manager.manager import TaskManager
from contextlib import asynccontextmanager
from task_manager.database import initialize_database
from task_manager.schemas import TaskCreate, TaskUpdate

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield

app = FastAPI(lifespan=lifespan)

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
            "completed": task.completed,
            "description": task.description
        }
        for task in tasks
    ]

@app.post("/tasks", status_code = status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    manager = TaskManager()

    task_id = manager.add_task(task.name, task.description)

    return {
        "message": "Task created successfully",
        "task_id": task_id,
        "name": task.name,
        "description": task.description
    }

@app.patch("/tasks/{task_id}")
def update_task(task_id: int, update: TaskUpdate):
    manager = TaskManager()

    updates = update.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    check = manager.update_task(task_id, **updates)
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
        "completed": task.completed,
        "description": task.description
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