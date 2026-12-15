from fastapi.testclient import TestClient
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import jwt
from datetime import datetime, timedelta, timezone

from task_manager.config import SECRET_KEY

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
    Base.metadata.create_all(bind=test_engine)
    with TestClient(api.app) as test_client:
        yield test_client

    test_engine.dispose()


@pytest.fixture
def authenticated_client(client):
    # Register a test user
    register_response = client.post(
        "/auth/register",
        json={
            "email": "test@example.com",
            "password": "TestPassword123"
        }
    )

    assert register_response.status_code == 201

    # Log in
    response = client.post(
        "/auth/login",
        json={
            "email": "test@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    # Attach JWT to subsequent requests
    client.headers.update({
        "Authorization": f"Bearer {token}"
    })

    return client


def test_create_task(authenticated_client):
    response = authenticated_client.post(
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


def test_get_tasks(authenticated_client):
    authenticated_client.post(
        "/tasks",
        json={
            "name": "Learn Python",
            "description": "Practice backend development"
        }
    )

    response = authenticated_client.get("/tasks")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["name"] == "Learn Python"
    assert data[0]["description"] == "Practice backend development"

def test_update_task(authenticated_client):
    create_response = authenticated_client.post(
        "/tasks",
        json={"name": "Learn FastAPI"}
    )

    task_id = create_response.json()["task_id"]

    response = authenticated_client.patch(
        f"/tasks/{task_id}",
        json={"completed": True}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["task_id"] == task_id
    assert data["completed"] is True


def test_update_task_name(authenticated_client):
    create_response = authenticated_client.post(
        "/tasks",
        json={"name": "Original task name"},
    )
    task_id = create_response.json()["task_id"]

    response = authenticated_client.patch(
        f"/tasks/{task_id}",
        json={"name": "Renamed task"},
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Renamed task"

    tasks_response = authenticated_client.get("/tasks")
    assert tasks_response.status_code == 200
    assert tasks_response.json()[0]["name"] == "Renamed task"


def test_delete_task(authenticated_client):
    create_response = authenticated_client.post(
        "/tasks",
        json={"name": "Task to delete"}
    )

    task_id = create_response.json()["task_id"]

    response = authenticated_client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["task_id"] == task_id

    get_response = authenticated_client.get("/tasks")

    assert get_response.status_code == 200
    assert len(get_response.json()) == 0

def test_update_nonexistent_task(authenticated_client):
    response = authenticated_client.patch(
        "/tasks/99999",
        json={"completed": True}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"


def test_create_task_with_empty_name(authenticated_client):
    response = authenticated_client.post(
        "/tasks",
        json={"name": ""}
    )

    assert response.status_code == 422

def test_get_tasks_by_completion_status(authenticated_client):
    authenticated_client.post(
        "/tasks",
        json={"name": "Completed task"}
    )

    authenticated_client.post(
        "/tasks",
        json={"name": "Pending task"}
    )

    tasks = authenticated_client.get("/tasks").json()

    completed_task_id = tasks[0]["task_id"]

    authenticated_client.patch(
        f"/tasks/{completed_task_id}",
        json={"completed": True}
    )

    response = authenticated_client.get("/tasks?completed=true")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["completed"] is True


def test_clear_task_description(authenticated_client):
    create_response = authenticated_client.post(
        "/tasks",
        json={
            "name": "Learn testing",
            "description": "Temporary description"
        }
    )

    task_id = create_response.json()["task_id"]

    response = authenticated_client.patch(
        f"/tasks/{task_id}",
        json={"description": None}
    )

    assert response.status_code == 200
    assert response.json()["description"] is None


def test_update_task_with_no_fields(authenticated_client):
    create_response = authenticated_client.post(
        "/tasks",
        json={"name": "Test empty update"}
    )

    task_id = create_response.json()["task_id"]

    response = authenticated_client.patch(
        f"/tasks/{task_id}",
        json={}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "No fields provided for update"

def test_delete_nonexistent_task(authenticated_client):
    response = authenticated_client.delete("/tasks/99999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to my first API"
    }


def test_unauthenticated_get_tasks(client):
    response = client.get("/tasks")

    assert response.status_code == 401
    assert response.json()["detail"] == "Authentication required"


def test_unauthenticated_create_task(client):
    response = client.post(
        "/tasks",
        json={"name": "Unauthorized task"}
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Authentication required"


def test_unauthenticated_update_task(client):
    response = client.patch(
        "/tasks/1",
        json={"completed": True}
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Authentication required"


def test_unauthenticated_delete_task(client):
    response = client.delete("/tasks/1")

    assert response.status_code == 401
    assert response.json()["detail"] == "Authentication required"


def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={
            "email": "newuser@example.com",
            "password": "SecurePassword123"
        }
    )

    assert response.status_code == 201
    assert response.json()["message"] == "User registered successfully"


def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={
            "email": "newuser@example.com",
            "password": "SecurePassword123"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["message"] == "User registered successfully"
    assert data["email"] == "newuser@example.com"
    assert isinstance(data["user_id"], int)


def test_register_duplicate_email(client):
    user_data = {
        "email": "duplicate@example.com",
        "password": "SecurePassword123"
    }

    # First registration
    first_response = client.post(
        "/auth/register",
        json=user_data
    )

    assert first_response.status_code == 201

    # Attempt registration with the same email
    second_response = client.post(
        "/auth/register",
        json=user_data
    )

    assert second_response.status_code == 409
    assert second_response.json()["detail"] == (
        "An account with this email already exists"
    )


def test_login_user(client):
    user_data = {
        "email": "login@example.com",
        "password": "SecurePassword123"
    }

    # Register user first
    register_response = client.post(
        "/auth/register",
        json=user_data
    )

    assert register_response.status_code == 201

    # Log in
    response = client.post(
        "/auth/login",
        json=user_data
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert isinstance(data["access_token"], str)
    assert len(data["access_token"]) > 0


def test_login_with_wrong_password(client):
    # Register user
    client.post(
        "/auth/register",
        json={
            "email": "wrongpass@example.com",
            "password": "CorrectPassword123"
        }
    )

    # Attempt login with incorrect password
    response = client.post(
        "/auth/login",
        json={
            "email": "wrongpass@example.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


def test_login_with_unknown_email(client):
    response = client.post(
        "/auth/login",
        json={
            "email": "unknown@example.com",
            "password": "SomePassword123"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


def test_invalid_token(client):
    client.headers.update({
        "Authorization": "Bearer invalid-token"
    })

    response = client.get("/tasks")

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid or expired token"


def test_expired_token(client):
    payload = {
        "sub": "1",
        "exp": datetime.now(timezone.utc) - timedelta(minutes=5)
    }

    expired_token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm="HS256"
    )

    client.headers.update({
        "Authorization": f"Bearer {expired_token}"
    })

    response = client.get("/tasks")

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid or expired token"


def test_user_cannot_access_another_users_task(authenticated_client):
    client = authenticated_client

    # User A creates a task
    create_response = client.post(
        "/tasks",
        json={
            "name": "User A private task",
            "description": "This belongs to User A"
        }
    )

    assert create_response.status_code == 201

    task_id = create_response.json()["task_id"]

    # Register User B
    client.post(
        "/auth/register",
        json={
            "email": "userb@example.com",
            "password": "UserBPassword123"
        }
    )

    # User B logs in
    login_response = client.post(
        "/auth/login",
        json={
            "email": "userb@example.com",
            "password": "UserBPassword123"
        }
    )

    assert login_response.status_code == 200

    user_b_token = login_response.json()["access_token"]

    # Switch from User A's token to User B's token
    client.headers.update({
        "Authorization": f"Bearer {user_b_token}"
    })

    # User B should not see User A's task
    get_response = client.get("/tasks")

    assert get_response.status_code == 200
    assert all(task["task_id"] != task_id for task in get_response.json())

    # User B should not update User A's task
    update_response = client.patch(
        f"/tasks/{task_id}",
        json={"name": "Unauthorized modification"}
    )

    assert update_response.status_code == 404

    # User B should not delete User A's task
    delete_response = client.delete(f"/tasks/{task_id}")

    assert delete_response.status_code == 404
