# Task Manager API

A Python-based task management REST API built with **FastAPI, SQLAlchemy, and PostgreSQL**. This project demonstrates backend software engineering principles, REST API development, relational database management, authentication, authorization, Docker containerization, database migrations, and automated testing.

The application supports user registration and login, secure password hashing, JWT-based authentication, and user-specific task management.

## Features

- User registration and login.
- Secure password hashing using Argon2.
- JWT-based authentication using PyJWT.
- Bearer-token authorization for protected endpoints.
- User-specific task ownership and data isolation.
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
- Continuous integration with GitHub Actions across Python 3.11 and 3.12.

## Technology Stack

| Category | Technology |
|---|---|
| Language | Python |
| API Framework | FastAPI |
| Data Validation | Pydantic |
| ORM | SQLAlchemy |
| Database | PostgreSQL / SQLite |
| Cloud Database | Neon |
| Authentication | JWT / PyJWT |
| Password Hashing | Argon2 |
| Migrations | Alembic |
| Containerization | Docker |
| Testing | pytest |
| HTTP Testing | HTTPX |
| Coverage | pytest-cov |
| CI | GitHub Actions |
| Version Control | Git / GitHub |

## Project Structure

```text
Task_Manager/
│
├── task_manager/
│   ├── __init__.py
│   ├── base.py
│   ├── config.py
│   ├── database.py
│   ├── dependencies.py
│   ├── manager.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   ├── task.py
│   └── tokens.py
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

1. **API Layer (`api.py`):** Exposes application functionality through HTTP endpoints using FastAPI.
2. **Schema Layer (`task_manager/schemas.py`):** Defines request validation and data structures using Pydantic.
3. **Application Layer (`task_manager/manager.py`):** Handles application-level task operations.
4. **Data Model Layer (`task_manager/models.py`):** Defines SQLAlchemy database models for users and tasks.
5. **Database Layer (`task_manager/database.py`):** Handles database connections, sessions, and CRUD operations.
6. **Security Layer (`task_manager/security.py`):** Handles password hashing and verification using Argon2.
7. **Token Layer (`task_manager/tokens.py`):** Creates and validates JWT access tokens.
8. **Dependency Layer (`task_manager/dependencies.py`):** Validates authenticated users and provides user identity to protected endpoints.
9. **Migration Layer (`migrations/`):** Manages database schema changes using Alembic.

### Database Architecture

The application supports SQLite for local development and PostgreSQL for persistent cloud storage.

Neon PostgreSQL is used as the cloud database. Alembic manages schema changes, while SQLAlchemy handles database interactions.

Each task belongs to a user through a user ID relationship. Task operations are scoped to the authenticated user to prevent access to another user's tasks.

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
SECRET_KEY=your-generated-secret-key
```

Generate a secure secret key using Python:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Use the generated value for `SECRET_KEY`.

For PostgreSQL, configure `DATABASE_URL` with your PostgreSQL connection string using the SQLAlchemy psycopg driver. For example:

```env
DATABASE_URL=postgresql+psycopg://username:password@host:5432/database
```

In production, both `DATABASE_URL` and `SECRET_KEY` must be configured. The application does not use development fallback values in production.

**Important:** Never commit `.env` files, secret keys, or database credentials to GitHub.

## Running the Application Locally

Apply database migrations:

```bash
alembic upgrade head
```

Start the FastAPI development server:

```bash
uvicorn api:app --reload --port 9000
```

Open the interactive API documentation:

```text
http://127.0.0.1:9000/docs
```

## Authentication

The application uses JWT bearer authentication.

### 1. Register a User

**POST** `/auth/register`

Example request:

```json
{
  "email": "user@example.com",
  "password": "your-secure-password"
}
```

Passwords are hashed using Argon2 before being stored. Plain-text passwords are never stored in the database.

### 2. Log In

**POST** `/auth/login`

Example request:

```json
{
  "email": "user@example.com",
  "password": "your-secure-password"
}
```

A successful login returns an access token.

Use the returned token when accessing protected endpoints:

```text
Authorization: Bearer <access_token>
```

Access tokens are signed using HS256 and expire after 30 minutes.

### 3. Authorize in Swagger UI

1. Open `/docs`.
2. Register a user through `/auth/register`.
3. Log in through `/auth/login`.
4. Copy the returned access token.
5. Click **Authorize** in Swagger UI.
6. Enter the token and authorize.
7. Use the protected task endpoints.

### Authorization and Data Isolation

All task endpoints require a valid access token.

The authenticated user's ID determines which tasks can be retrieved, created, updated, or deleted. A user cannot manage another user's tasks simply by supplying their task ID.

## API Endpoints

### Authentication

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | `/auth/register` | Register a new user | No |
| POST | `/auth/login` | Authenticate and obtain a JWT | No |

### Task Management

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| GET | `/` | Welcome message | No |
| GET | `/tasks` | Retrieve authenticated user's tasks | Yes |
| GET | `/tasks?completed=true` | Retrieve completed tasks | Yes |
| GET | `/tasks?completed=false` | Retrieve incomplete tasks | Yes |
| POST | `/tasks` | Create a task | Yes |
| PATCH | `/tasks/{task_id}` | Partially update a task | Yes |
| DELETE | `/tasks/{task_id}` | Delete a task | Yes |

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

### Continuous Integration

GitHub Actions automatically runs the test suite against:

- Python 3.11
- Python 3.12

Both CI jobs currently pass.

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
- FastAPI dependency injection
- Pydantic validation
- Password hashing and verification
- JWT authentication
- Bearer-token authorization
- User-specific resource ownership
- Partial resource updates
- Exception handling
- Logging
- Database migrations
- Docker containerization
- Unit and integration testing
- Test coverage
- Continuous integration
- Git and version control

## Future Improvements

- Frontend interface using React and TypeScript.
- Improved production observability and monitoring.
- Deployment automation and continuous delivery.
- Additional security hardening and rate limiting.

## Author

**Gideon Amo Appau**

GitHub: [Amo-Gideon](https://github.com/Amo-Gideon)

Repository: [Task Manager](https://github.com/Amo-Gideon/Task_Manager)