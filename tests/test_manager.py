
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from task_manager import database
from task_manager.base import Base
from task_manager.manager import TaskManager
from task_manager.database import update_task as db_update_task
from task_manager.task import Task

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

    yield TaskManager()

    test_engine.dispose()


def test_add_task(manager):
    task_id = manager.add_task("Build Agent Harness")

    tasks = manager.get_tasks()

    assert len(tasks) == 1
    assert tasks[0].task_id == task_id
    assert tasks[0].name == "Build Agent Harness"
    assert tasks[0].completed is False


def test_add_task_with_description(manager):
    task_id = manager.add_task(
        "Build Agent Harness",
        "Learn to build reliable AI agents"
    )

    tasks = manager.get_tasks()

    assert len(tasks) == 1
    assert tasks[0].task_id == task_id
    assert tasks[0].name == "Build Agent Harness"
    assert tasks[0].description == "Learn to build reliable AI agents"


def test_update_task_description(manager):
    task_id = manager.add_task(
        "Build Agent Harness",
        "Old description"
    )

    result = manager.update_task(
        task_id,
        description="New description"
    )

    tasks = manager.get_tasks()

    assert result is True
    assert tasks[0].description == "New description"
    assert tasks[0].completed is False

def test_update_task_rejects_invalid_field(manager):
    task_id = manager.add_task("Build Agent Harness")

    with pytest.raises(ValueError):
        db_update_task(task_id, name="Changed name")

def test_update_task_with_no_fields(manager):
    task_id = manager.add_task("Build Agent Harness")

    result = manager.update_task(task_id)

    assert result is False

def test_clear_task_description(manager):
    task_id = manager.add_task(
        "Build Agent Harness",
        "Old description"
    )

    result = manager.update_task(
        task_id,
        description=None
    )

    tasks = manager.get_tasks()

    assert result is True
    assert tasks[0].description is None

def test_update_task(manager):
    task_id = manager.add_task("Build Agent Harness")

    result = manager.update_task(task_id, completed=True)

    tasks = manager.get_tasks()

    assert result is True
    assert tasks[0].completed is True


def test_update_task_to_incomplete(manager):
    task_id = manager.add_task("Build Agent Harness")

    manager.update_task(task_id, completed=True)
    result = manager.update_task(task_id, completed=False)

    tasks = manager.get_tasks()

    assert result is True
    assert tasks[0].completed is False


def test_update_nonexistent_task(manager):
    result = manager.update_task(99, completed=True)

    assert result is False


def test_delete_task(manager):
    task_id = manager.add_task("Build Agent Harness")

    result = manager.delete_task(task_id)

    assert result is True
    assert manager.get_tasks() == []


def test_delete_nonexistent_task(manager):
    result = manager.delete_task(99)

    assert result is False

def test_mark_completed():
    task = Task(
        task_id=1,
        name="Learn Python"
    )

    task.mark_completed()

    assert task.completed is True
