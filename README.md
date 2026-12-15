# Task Manager

A full-stack task management application built with **React, TypeScript, FastAPI, SQLAlchemy, and PostgreSQL**.

The project demonstrates practical software engineering skills across frontend development, REST API design, authentication, authorization, relational database management, Docker, database migrations, automated testing, and cloud deployment.

## Live Application

- **Frontend:** [Task Manager](https://task-manager-app-gideon.netlify.app/)
- **Backend API:** [Task Manager API](https://task-manager-api-rqom.onrender.com/)
- **Interactive API Documentation:** [Swagger UI](https://task-manager-api-rqom.onrender.com/docs)

The frontend is deployed on Netlify, the backend API on Render, and the production database is hosted on Neon PostgreSQL.

## Features

### Frontend

- User registration and login.
- JWT-based authentication.
- Task creation, retrieval, editing, and deletion.
- Task completion status management.
- Task status updates.
- Integration with the backend REST API.
- React and TypeScript application architecture.

### Backend

- User registration and login.
- Secure password hashing using Argon2.
- JWT-based authentication using PyJWT.
- Bearer-token authorization for protected endpoints.
- User-specific task ownership and data isolation.
- Create, retrieve, update, and delete tasks.
- Task filtering by completion status.
- Request validation using Pydantic.
- SQLite and PostgreSQL database support.
- Neon PostgreSQL integration.
- Database migrations using Alembic.
- Docker containerization.
- Automated testing using pytest.
- Test coverage reporting using pytest-cov.
- Continuous integration with GitHub Actions.

## Technology Stack

| Category             | Technology          |
| -------------------- | ------------------- |
| Frontend             | React               |
| Programming Language | TypeScript          |
| Frontend Build Tool  | Vite                |
| Styling              | Tailwind CSS        |
| Backend Language     | Python              |
| API Framework        | FastAPI             |
| Data Validation      | Pydantic            |
| ORM                  | SQLAlchemy          |
| Database             | PostgreSQL / SQLite |
| Cloud Database       | Neon                |
| Authentication       | JWT / PyJWT         |
| Password Hashing     | Argon2              |
| Migrations           | Alembic             |
| Containerization     | Docker              |
| Testing              | pytest              |
| HTTP Testing         | HTTPX               |
| Coverage             | pytest-cov          |
| CI                   | GitHub Actions      |
| Frontend Hosting     | Netlify             |
| Backend Hosting      | Render              |
| Version Control      | Git / GitHub        |

## Architecture

The application follows a client-server architecture.

1. **Frontend:** React and TypeScript provide the user interface.
2. **API Layer (`api.py`):** FastAPI exposes application functionality through HTTP endpoints.
3. **Schema Layer (`task_manager/schemas.py`):** Defines request validation and data structures using Pydantic.
4. **Application Layer (`task_manager/manager.py`):** Handles application-level task operations.
5. **Data Model Layer (`task_manager/models.py`):** Defines SQLAlchemy database models.
6. **Database Layer (`task_manager/database.py`):** Handles database connections and sessions.
7. **Security Layer (`task_manager/security.py`):** Handles password hashing and verification.
8. **Token Layer (`task_manager/tokens.py`):** Creates and validates JWT access tokens.
9. **Dependency Layer (`task_manager/dependencies.py`):** Validates authenticated users and provides user identity to protected endpoints.
10. **Migration Layer (`migrations/`):** Manages database schema changes using Alembic.

### Deployment Architecture

- **Netlify:** Hosts the React frontend.
- **Render:** Hosts the FastAPI backend.
- **Neon:** Provides the PostgreSQL cloud database.

The frontend communicates with the backend through HTTP requests. JWT bearer tokens are used to authenticate requests to protected API endpoints.

### Database Architecture

The application supports SQLite for local development and PostgreSQL for persistent cloud storage.

Neon PostgreSQL is used as the production database. Alembic manages schema changes, while SQLAlchemy handles database interactions.

Each task belongs to a user through a user ID relationship. Task operations are scoped to the authenticated user to prevent unauthorized access to another user's tasks.

## Project Structure

```text
Task_Manager/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── api/
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── ...
│   ├── package.json
│   ├── vite.config.ts
│   └── ...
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
├── migrations/
├── api.py
├── alembic.ini
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10+
- Node.js and npm
- Git
- Docker Desktop (optional, for containerized deployment)

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Amo-Gideon/Task_Manager.git
cd Task_Manager
```

### 2. Set Up the Backend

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

### 3. Configure Backend Environment Variables

Create a `.env` file in the project root.

For local SQLite development:

```env
DATABASE_URL=sqlite:///./task_manager.db
APP_ENV=development
APP_PORT=9000
SECRET_KEY=your-generated-secret-key
```

Generate a secure secret key:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Use the generated value for `SECRET_KEY`.

For PostgreSQL, configure `DATABASE_URL` with your PostgreSQL connection string.

```env
DATABASE_URL=postgresql+psycopg://username:password@host:5432/database
```

Never commit `.env` files, secret keys, or database credentials to GitHub.

### 4. Run Database Migrations

```bash
alembic upgrade head
```

### 5. Start the Backend

```bash
uvicorn api:app --reload --port 9000
```

The API will be available at:

```text
http://127.0.0.1:9000
```

Interactive API documentation:

```text
http://127.0.0.1:9000/docs
```

### 6. Set Up the Frontend

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file inside the `frontend/` directory:

```env
VITE_API_BASE_URL=http://127.0.0.1:9000
```

Start the frontend development server:

```bash
npm run dev
```

The frontend will normally be available at:

```text
http://localhost:5173
```

## Authentication

The application uses JWT bearer authentication.

### 1. Register

**POST** `/auth/register`

Example request:

```json
{
  "email": "user@example.com",
  "password": "your-secure-password"
}
```

Passwords are hashed using Argon2 before being stored.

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

Access tokens are signed using HS256 and expire after 30 minutes.

### 3. Authorization and Data Isolation

Protected task endpoints require a valid access token.

The authenticated user's ID determines which tasks can be retrieved, created, updated, or deleted. Users cannot manage another user's tasks simply by supplying another task ID.

## API Endpoints

### Authentication

| Method | Endpoint         | Description                   | Authentication |
| ------ | ---------------- | ----------------------------- | -------------- |
| POST   | `/auth/register` | Register a new user           | No             |
| POST   | `/auth/login`    | Authenticate and obtain a JWT | No             |

### Task Management

| Method | Endpoint                 | Description               | Authentication |
| ------ | ------------------------ | ------------------------- | -------------- |
| GET    | `/`                      | Welcome message           | No             |
| GET    | `/tasks`                 | Retrieve user's tasks     | Yes            |
| GET    | `/tasks?completed=true`  | Retrieve completed tasks  | Yes            |
| GET    | `/tasks?completed=false` | Retrieve incomplete tasks | Yes            |
| POST   | `/tasks`                 | Create a task             | Yes            |
| PATCH  | `/tasks/{task_id}`       | Partially update a task   | Yes            |
| DELETE | `/tasks/{task_id}`       | Delete a task             | Yes            |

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

Apply migrations:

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

Generate a migration after modifying database models:

```bash
alembic revision --autogenerate -m "describe your change"
```

Review generated migration files before applying them.

## Docker Deployment

Build and start the backend application:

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

Run the complete backend test suite:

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

## Future Improvements

- Forgot-password and secure password-reset functionality.
- Email verification.
- Change-password functionality.
- Task priorities and due dates.
- Categories and tags.
- Task search, filtering, and sorting.
- Dashboard with task statistics.
- User profile and account settings.
- Improved production monitoring and observability.
- API rate limiting and additional security hardening.
- Expanded automated frontend and backend tests.

## Concepts Demonstrated

- Python classes and objects.
- Object-oriented programming.
- Python packages and modules.
- Type hints and data validation.
- Separation of concerns.
- React component architecture.
- TypeScript.
- REST API design.
- HTTP methods and status codes.
- SQL and relational databases.
- SQLAlchemy ORM.
- PostgreSQL integration.
- FastAPI dependency injection.
- Pydantic validation.
- Password hashing and verification.
- JWT authentication.
- Bearer-token authorization.
- User-specific resource ownership.
- Partial resource updates.
- Exception handling and logging.
- Database migrations.
- Docker containerization.
- Unit and integration testing.
- Test coverage.
- Continuous integration.
- Cloud deployment.
- Git and version control.

## Author

**Gideon Amo Appau**

- GitHub: [Amo-Gideon](https://github.com/Amo-Gideon)
- Repository: [Task Manager](https://github.com/Amo-Gideon/Task_Manager)
- Live Application: [Task Manager](https://task-manager-app-gideon.netlify.app/)
