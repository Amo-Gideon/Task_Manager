from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .base import Base
from .models import TaskModel, UserModel
from .config import DATABASE_URL


connect_args = {}

if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}


engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

def initialize_database():
    from . import models

    Base.metadata.create_all(bind=engine)

def add_task(
    user_id: int,
    name: str,
    description: str | None = None
) -> int:

    db = SessionLocal()

    task = TaskModel(
        user_id=user_id,
        name=name,
        completed=False,
        description=description
    )

    try:
        db.add(task)
        db.commit()
        task_id = task.task_id
        return task_id
    finally:
        db.close()

def get_tasks(user_id: int):
    db = SessionLocal()

    try:
        tasks = db.query(TaskModel).filter(
            TaskModel.user_id == user_id
        ).all()
        return tasks
    finally:
        db.close()


def update_task(user_id: int, task_id: int, **updates) -> bool:
    db = SessionLocal()

    try:
        task = (
            db.query(TaskModel)
            .filter(
                TaskModel.task_id == task_id,
                TaskModel.user_id == user_id
            )
            .first()
        )

        if task is None:
            return False

        allowed_fields = {"completed", "description"}

        if not updates:
            return False

        for field, value in updates.items():
            if field not in allowed_fields:
                raise ValueError(f"Field '{field}' cannot be updated")

            setattr(task, field, value)

        db.commit()
        return True

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def delete_task(user_id: int, task_id: int) -> bool:
    db = SessionLocal()

    try:
        task = (
            db.query(TaskModel)
            .filter(
                TaskModel.task_id == task_id,
                TaskModel.user_id == user_id
            )
            .first()
        )

        if task is None:
            return False
        db.delete(task)
        db.commit()
        return True

    finally:
        db.close()


def create_user(email: str, password_hash: str) -> int:
    db = SessionLocal()

    try:
        user = UserModel(
            email=email,
            password_hash=password_hash
        )

        db.add(user)
        db.commit()

        return user.user_id

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_user_by_email(email: str):
    db = SessionLocal()

    try:
        user = db.query(UserModel).filter(
            UserModel.email == email
        ).first()

        return user

    finally:
        db.close()


def get_user_by_id(user_id: int):
    db = SessionLocal()

    try:
        user = db.query(UserModel).filter(
            UserModel.user_id == user_id
        ).first()

        return user

    finally:
        db.close()