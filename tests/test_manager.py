
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from task_manager import database
from task_manager.base import Base
from task_manager.manager import TaskManager
from task_manager.database import update_task as db_update_task
from task_manager.task import Task
from task_manager.models import UserModel

@pytest.fixture
def manager(tmp_path, monkeypatch):
    db_path = tmp_path / "test_tasks.db"

    test_engine = create_engine(
        f"sqlite:///{db_path}",
        connect_args={"check_same_thread": False}
    )

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False
    )

    monkeypatch.setattr(database, "SessionLocal", TestingSessionLocal)

    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    test_user = UserModel(
        email="manager-test@example.com",
        password_hash="test-hash"
    )

    db.add(test_user)
    db.commit()

    test_user_id = test_user.user_id

    db.close()

    test_manager = TaskManager()
    test_manager.test_user_id = test_user_id

    yield test_manager

def test_add_task(manager):
    task_id = manager.add_task(
        manager.test_user_id,
        "Build Agent Harness"
    )

    assert task_id == 1


def test_add_task_with_description(manager):
    task_id = manager.add_task(
        manager.test_user_id,
        "Build Agent Harness",
        "Create an execution loop with tools"
    )

    tasks = manager.get_tasks(manager.test_user_id)

    assert tasks[0].task_id == task_id
    assert tasks[0].description == "Create an execution loop with tools"


def test_update_task_description(manager):
    task_id = manager.add_task(
        manager.test_user_id,
        "Build Agent Harness"
    )

    result = manager.update_task(
        manager.test_user_id,
        task_id,
        description="Add calculator and file reader tools"
    )

    assert result is True

    tasks = manager.get_tasks(manager.test_user_id)

    assert tasks[0].description == "Add calculator and file reader tools"

def test_update_task_rejects_invalid_field(manager):
    task_id = manager.add_task(
        manager.test_user_id,
        "Build Agent Harness"
    )

    with pytest.raises(ValueError):
        db_update_task(
            manager.test_user_id,
            task_id,
            unsupported_field="Changed name"
        )


def test_update_task_name(manager):
    task_id = manager.add_task(
        manager.test_user_id,
        "Build Agent Harness"
    )

    result = manager.update_task(
        manager.test_user_id,
        task_id,
        name="Build production task editor"
    )

    assert result is True
    assert manager.get_tasks(manager.test_user_id)[0].name == "Build production task editor"

def test_clear_task_description(manager):
    task_id = manager.add_task(
        manager.test_user_id,
        "Build Agent Harness",
        "Old description"
    )

    result = manager.update_task(
        manager.test_user_id,
        task_id,
        description=None
    )

    tasks = manager.get_tasks(manager.test_user_id)

    assert result is True
    assert tasks[0].description is None


def test_update_task(manager):
    task_id = manager.add_task(
        manager.test_user_id,
        "Build Agent Harness"
    )

    result = manager.update_task(
        manager.test_user_id,
        task_id,
        completed=True
    )

    tasks = manager.get_tasks(manager.test_user_id)

    assert result is True
    assert tasks[0].completed is True


def test_update_task_to_incomplete(manager):
    task_id = manager.add_task(
        manager.test_user_id,
        "Build Agent Harness"
    )

    manager.update_task(
        manager.test_user_id,
        task_id,
        completed=True
    )

    result = manager.update_task(
        manager.test_user_id,
        task_id,
        completed=False
    )

    tasks = manager.get_tasks(manager.test_user_id)

    assert result is True
    assert tasks[0].completed is False


def test_update_nonexistent_task(manager):
    result = manager.update_task(
        manager.test_user_id,
        99,
        completed=True
    )

    assert result is False


def test_delete_task(manager):
    task_id = manager.add_task(
        manager.test_user_id,
        "Build Agent Harness"
    )

    result = manager.delete_task(
        manager.test_user_id,
        task_id
    )

    assert result is True
    assert manager.get_tasks(manager.test_user_id) == []


def test_delete_nonexistent_task(manager):
    result = manager.delete_task(
        manager.test_user_id,
        99
    )

    assert result is False

def test_mark_completed():
    task = Task(
        task_id=1,
        name="Learn Python"
    )

    task.mark_completed()

    assert task.completed is True
