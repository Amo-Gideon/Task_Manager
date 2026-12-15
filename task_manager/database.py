from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .base import Base
from .models import TaskModel, UserModel
from .config import DATABASE_URL
import logging
from sqlalchemy.exc import OperationalError

connect_args = {}
engine_options = {
    "pool_pre_ping": True,
    "pool_recycle": 300,
}

if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}
else:
    # Render instances are long-lived, while Neon can close idle TLS connections.
    # Keep the per-process client pool deliberately small; Neon should receive its
    # pooled endpoint for application traffic.
    connect_args = {"connect_timeout": 10}
    engine_options.update(
        pool_size=2,
        max_overflow=0,
        pool_timeout=30,
    )


engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    **engine_options,
)

logger = logging.getLogger(__name__)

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

        allowed_fields = {"name", "completed", "description"}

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


def _get_user_by_id_once(user_id: int):
    db = SessionLocal()

    try:
        user = db.query(UserModel).filter(
            UserModel.user_id == user_id
        ).first()
        return user

    finally:
        db.close()


def get_user_by_id(user_id: int):
    """Fetch an authenticated user, retrying one invalidated read connection.

    This is intentionally limited to an idempotent SELECT.  Writes are never
    retried here because a connection loss after commit could duplicate a change.
    """
    for attempt in range(2):
        try:
            return _get_user_by_id_once(user_id)
        except OperationalError as error:
            if attempt == 0 and error.connection_invalidated:
                logger.warning("Retrying authenticated-user lookup after a database disconnect")
                continue
            raise
