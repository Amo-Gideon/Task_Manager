# Task Manager

A Python-based task management application built to demonstrate software engineering principles, database integration, REST API development, and automated testing.

The application provides both a command-line interface (CLI) and a REST API powered by FastAPI, with SQLite for persistent data storage.

## Features

- Create, retrieve, update, and delete tasks.
- Automatically generate unique task IDs.
- Mark tasks as completed or incomplete.
- Filter tasks by completion status through the REST API.
- Persist task data using SQLite.
- Automatically initialize the database when the CLI or API starts.
- Validate API request data using Pydantic.
- Handle nonexistent task IDs with appropriate HTTP errors.
- Log application events.
- Automated testing using pytest.

## Project Structure

```text
Task_Manager/
│
├── task_manager/
│   ├── __init__.py
│   ├── task.py
│   └── manager.py
│
├── tests/
│   └── test_manager.py
│
├── api.py
├── database.py
├── main.py
├── logging_demo.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Architecture

The application follows a layered structure:

1. **CLI (`main.py`):** Provides an interactive interface for managing tasks.
2. **REST API (`api.py`):** Exposes task management functionality through HTTP endpoints using FastAPI.
3. **Task Manager (`task_manager/manager.py`):** Handles application-level task operations.
4. **Task Model (`task_manager/task.py`):** Defines the task data structure.
5. **Database Layer (`database.py`):** Handles SQLite database connections and CRUD operations.

SQLite serves as the persistent storage layer.

## Requirements

- Python 3.10+
- Dependencies listed in `requirements.txt`

## Installation

Clone the repository:

```bash
git clone https://github.com/Amo-Gideon/Task_Manager.git
cd Task_Manager
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

On Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

### 1. Command-Line Interface

Start the CLI:

```bash
python main.py
```

The application automatically initializes the SQLite database when it starts.

### 2. REST API

Start the FastAPI development server:

```bash
uvicorn api:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks?completed=true` | Retrieve completed tasks |
| GET | `/tasks?completed=false` | Retrieve incomplete tasks |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{task_id}` | Update task completion status |
| DELETE | `/tasks/{task_id}` | Delete a task |

The API automatically initializes the database through FastAPI's lifespan mechanism.

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

The tests use temporary SQLite databases to isolate test data from the application's actual database.

## Concepts Demonstrated

- Python classes and objects
- Object-oriented programming
- Dataclasses
- Type hints
- Python packages and imports
- Separation of concerns
- SQLite and SQL operations
- Database CRUD operations
- Database initialization
- HTTP methods and REST API design
- FastAPI application lifecycle
- Pydantic data validation
- Exception handling
- Logging
- Automated testing with pytest
- Git and version control

## Future Improvements

- Authentication and authorization.
- Docker containerization.
- Continuous integration and deployment (CI/CD).
- API integration tests.
- Frontend interface.
- Production deployment.
- Improved database configuration and connection management.

## Author

**Gideon Amo Appau**

GitHub: [Amo-Gideon](https://github.com/Amo-Gideon)

Repository: [Task Manager](https://github.com/Amo-Gideon/Task_Manager)