from fastapi.testclient import TestClient
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from task_manager import database
from task_manager.base import Base
import api

@pytest.fixture
def client(tmp_path, monkeypatch):
    db_path = tmp_path / "test_api.db"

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

    monkeypatch.setattr(
        api,
        "initialize_database",
        lambda: Base.metadata.create_all(bind=test_engine)
    )

    with TestClient(api.app) as test_client:
        yield test_client

    test_engine.dispose()

def test_create_task(client):
    response = client.post(
        "/tasks",
        json={
            "name": "Learn API testing",
            "description": "Practice FastAPI integration tests"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Learn API testing"
    assert data["description"] == "Practice FastAPI integration tests"


def test_get_tasks(client):
    client.post(
        "/tasks",
        json={
            "name": "Learn Python",
            "description": "Practice backend development"
        }
    )

    response = client.get("/tasks")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["name"] == "Learn Python"
    assert data[0]["description"] == "Practice backend development"

def test_update_task(client):
    create_response = client.post(
        "/tasks",
        json={"name": "Learn FastAPI"}
    )

    task_id = create_response.json()["task_id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"completed": True}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["task_id"] == task_id
    assert data["completed"] is True


def test_delete_task(client):
    create_response = client.post(
        "/tasks",
        json={"name": "Task to delete"}
    )

    task_id = create_response.json()["task_id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["task_id"] == task_id

    get_response = client.get("/tasks")

    assert get_response.status_code == 200
    assert len(get_response.json()) == 0

def test_update_nonexistent_task(client):
    response = client.patch(
        "/tasks/99999",
        json={"completed": True}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"


def test_create_task_with_empty_name(client):
    response = client.post(
        "/tasks",
        json={"name": ""}
    )

    assert response.status_code == 422

def test_get_tasks_by_completion_status(client):
    client.post(
        "/tasks",
        json={"name": "Completed task"}
    )

    client.post(
        "/tasks",
        json={"name": "Pending task"}
    )

    tasks = client.get("/tasks").json()

    completed_task_id = tasks[0]["task_id"]

    client.patch(
        f"/tasks/{completed_task_id}",
        json={"completed": True}
    )

    response = client.get("/tasks?completed=true")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["completed"] is True


def test_clear_task_description(client):
    create_response = client.post(
        "/tasks",
        json={
            "name": "Learn testing",
            "description": "Temporary description"
        }
    )

    task_id = create_response.json()["task_id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"description": None}
    )

    assert response.status_code == 200
    assert response.json()["description"] is None


def test_update_task_with_no_fields(client):
    create_response = client.post(
        "/tasks",
        json={"name": "Test empty update"}
    )

    task_id = create_response.json()["task_id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "No fields provided for update"

def test_delete_nonexistent_task(client):
    response = client.delete("/tasks/99999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to my first API"
    }