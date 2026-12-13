# Task Manager API

A Python-based task management application built with **FastAPI, SQLAlchemy, and PostgreSQL**. This project demonstrates backend software engineering principles, REST API development, database management, Docker containerization, database migrations, and automated testing.

The application supports creating, retrieving, updating, deleting, and filtering tasks through a REST API.

## Features

- Create, retrieve, update, and delete tasks.
- Automatically generate unique task IDs.
- Store task names, descriptions, and completion status.
- Filter tasks by completion status.
- Validate incoming API data using Pydantic.
- Persist data using SQLite or PostgreSQL.
- Integrate with Neon PostgreSQL.
- Manage database schema changes using Alembic.
- Containerize the application using Docker.
- Log application events.
- Automated unit and API integration testing using pytest.
- Test coverage reporting using pytest-cov.

## Technology Stack

| Category | Technology |
|---|---|
| Language | Python |
| API Framework | FastAPI |
| Data Validation | Pydantic |
| ORM | SQLAlchemy |
| Database | PostgreSQL / SQLite |
| Cloud Database | Neon |
| Migrations | Alembic |
| Containerization | Docker |
| Testing | pytest |
| Coverage | pytest-cov |
| Version Control | Git |

## Project Structure

```text
Task_Manager/
│
├── task_manager/
│   ├── __init__.py
│   ├── base.py
│   ├── config.py
│   ├── database.py
│   ├── manager.py
│   ├── models.py
│   ├── schemas.py
│   └── task.py
│
├── tests/
│   ├── test_api.py
│   └── test_manager.py
│
├── migrations/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
│
├── api.py
├── alembic.ini
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── README.md
└── .gitignore
```

## Architecture

The application follows a layered backend architecture:

1. **API Layer (`api.py`):** Exposes task management functionality through HTTP endpoints using FastAPI.
2. **Schema Layer (`task_manager/schemas.py`):** Defines request validation and data structures using Pydantic.
3. **Application Layer (`task_manager/manager.py`):** Handles application-level task operations.
4. **Data Model Layer (`task_manager/models.py`):** Defines SQLAlchemy database models.
5. **Database Layer (`task_manager/database.py`):** Handles database connections, sessions, and CRUD operations.
6. **Migration Layer (`migrations/`):** Manages database schema changes using Alembic.

### Database Architecture

The application supports SQLite for local development and PostgreSQL for persistent cloud storage.

Neon PostgreSQL is used as the cloud database in the Docker deployment.

## Requirements

- Python 3.10+
- pip
- Git
- Docker Desktop (for containerized deployment)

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

Activate it on Windows:

```bash
.venv\Scripts\activate
```

On Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root.

For local SQLite development:

```env
DATABASE_URL=sqlite:///./task_manager.db
APP_ENV=development
APP_PORT=9000
```

For PostgreSQL, configure `DATABASE_URL` with your PostgreSQL connection string using the SQLAlchemy psycopg driver.

**Important:** Never commit `.env` files or database credentials to GitHub.

## Running the Application Locally

Start the FastAPI development server:

```bash
uvicorn api:app --reload --port 9000
```

Open the interactive API documentation:

```text
http://127.0.0.1:9000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks?completed=true` | Retrieve completed tasks |
| GET | `/tasks?completed=false` | Retrieve incomplete tasks |
| POST | `/tasks` | Create a task |
| PATCH | `/tasks/{task_id}` | Partially update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

### Example: Create a Task

```json
{
  "name": "Learn FastAPI",
  "description": "Build and test REST APIs"
}
```

### Example: Update a Task

```json
{
  "completed": true
}
```

The PATCH endpoint supports partial updates, meaning clients only need to provide the fields they want to change.

## Database Migrations

Alembic is used to manage database schema changes.

Apply existing migrations:

```bash
alembic upgrade head
```

Check the current migration:

```bash
alembic current
```

View migration history:

```bash
alembic history
```

Generate a new migration after modifying database models:

```bash
alembic revision --autogenerate -m "describe your change"
```

Review generated migration files before applying them.

## Docker Deployment

Build and start the application:

```bash
docker compose up --build -d
```

Check running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f app
```

The API is accessible at:

```text
http://localhost:8000/docs
```

The Docker configuration maps host port `8000` to application port `9000`.

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

Run tests with coverage:

```bash
python -m pytest --cov=task_manager --cov=api --cov-report=term-missing -v
```

The tests use isolated temporary SQLite databases to avoid modifying the application's actual database.

### Current Test Results

- Total tests: 23
- Tests passed: 23
- Overall code coverage: 98%
- API module coverage: 100%

## Concepts Demonstrated

- Python classes and objects
- Object-oriented programming
- Dataclasses and type hints
- Python packages and modules
- Separation of concerns
- SQL and relational databases
- SQLAlchemy ORM
- Database CRUD operations
- PostgreSQL integration
- REST API design
- HTTP methods and status codes
- FastAPI application lifecycle
- Pydantic validation
- Partial resource updates
- Exception handling
- Logging
- Database migrations
- Docker containerization
- Unit and integration testing
- Test coverage
- Git and version control

## Future Improvements

- User registration and authentication.
- Password hashing and JWT-based authentication.
- Authorization and user-specific task management.
- Frontend interface using React.
- Continuous integration and deployment (CI/CD).
- Improved production security and observability.

## Author

**Gideon Amo Appau**

GitHub: [Amo-Gideon](https://github.com/Amo-Gideon)

Repository: [Task Manager](https://github.com/Amo-Gideon/Task_Manager)
