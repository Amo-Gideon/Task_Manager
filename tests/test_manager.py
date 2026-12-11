
import sqlite3
import pytest
import database
from task_manager.manager import TaskManager


@pytest.fixture
def manager(tmp_path, monkeypatch):
    db_path = tmp_path / "test_tasks.db"

    monkeypatch.setattr(
        database,
        "get_connection",
        lambda: sqlite3.connect(db_path)
    )

    database.initialize_database()

    return TaskManager()


def test_add_task(manager):
    task_id = manager.add_task("Build Agent Harness")

    tasks = manager.get_tasks()

    assert len(tasks) == 1
    assert tasks[0].task_id == task_id
    assert tasks[0].name == "Build Agent Harness"
    assert tasks[0].completed is False


def test_update_task(manager):
    task_id = manager.add_task("Build Agent Harness")

    result = manager.update_task(task_id, True)

    tasks = manager.get_tasks()

    assert result is True
    assert tasks[0].completed is True


def test_update_task_to_incomplete(manager):
    task_id = manager.add_task("Build Agent Harness")

    manager.update_task(task_id, True)
    result = manager.update_task(task_id, False)

    tasks = manager.get_tasks()

    assert result is True
    assert tasks[0].completed is False


def test_update_nonexistent_task(manager):
    result = manager.update_task(99, True)

    assert result is False


def test_delete_task(manager):
    task_id = manager.add_task("Build Agent Harness")

    result = manager.delete_task(task_id)

    assert result is True
    assert manager.get_tasks() == []


def test_delete_nonexistent_task(manager):
    result = manager.delete_task(99)

    assert result is False
