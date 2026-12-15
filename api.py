from fastapi import FastAPI, status, HTTPException, Depends
from task_manager.manager import TaskManager
from task_manager.database import create_user, get_user_by_email
from task_manager.schemas import TaskCreate, TaskUpdate, UserCreate, UserLogin
from task_manager.security import hash_password, verify_password
from sqlalchemy.exc import IntegrityError
from task_manager.tokens import create_access_token
from task_manager.dependencies import get_current_user
from fastapi.middleware.cors import CORSMiddleware
import time

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Welcome to my first API"}

@app.post("/auth/register", status_code=status.HTTP_201_CREATED)
def register_user(user: UserCreate):
    password_hash = hash_password(user.password)

    try:
        user_id = create_user(user.email, password_hash)

    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists"
        )

    return {
        "message": "User registered successfully",
        "user_id": user_id,
        "email": user.email
    }

@app.post("/auth/login")
def login_user(user: UserLogin):
    existing_user = get_user_by_email(user.email)

    if existing_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not verify_password(existing_user.password_hash, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token = create_access_token(existing_user.user_id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@app.get("/tasks")
def get_tasks(
    completed: bool | None = None,
    current_user: int = Depends(get_current_user),
):
    start = time.perf_counter()

    manager = TaskManager()
    tasks = manager.get_tasks(current_user)

    elapsed = time.perf_counter() - start
    print(f"Task database retrieval: {elapsed:.3f} seconds")

    if completed is not None:
        tasks = [task for task in tasks if task.completed == completed]

    return [
        {
            "task_id": task.task_id,
            "name": task.name,
            "completed": task.completed,
            "description": task.description,
        }
        for task in tasks
    ]

@app.post("/tasks", status_code = status.HTTP_201_CREATED)
def create_task(
    task: TaskCreate,
    current_user: int = Depends(get_current_user)
):
    manager = TaskManager()

    task_id = manager.add_task(
        current_user,
        task.name,
        task.description
    )

    return {
        "message": "Task created successfully",
        "task_id": task_id,
        "name": task.name,
        "description": task.description
    }

@app.patch("/tasks/{task_id}")
def update_task(
    task_id: int,
    update: TaskUpdate,
    current_user: int = Depends(get_current_user)
):
    manager = TaskManager()

    updates = update.model_dump(exclude_unset=True)
    print("DEBUG UPDATE:", update)
    print("DEBUG UPDATES:", updates)
    if not updates:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    check = manager.update_task(current_user, task_id, **updates)
    if not check:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    tasks = manager.get_tasks(current_user)
    task = next(task for task in tasks if task.task_id == task_id)

    return {
        "message": "Task updated successfully",
        "task_id": task.task_id,
        "name": task.name,
        "completed": task.completed,
        "description": task.description
    }

@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    current_user: int = Depends(get_current_user)
):
    print(f"DELETE DEBUG: task_id={task_id}, user_id={current_user}")

    manager = TaskManager()
    check = manager.delete_task(current_user, task_id)

    print(f"DELETE DEBUG: result={check}")

    if not check:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task deleted successfully",
        "task_id": task_id
    }