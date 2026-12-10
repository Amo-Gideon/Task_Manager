# Task Manager

A simple task management application built with Python. This project demonstrates object-oriented programming, modular code organization, JSON persistence, logging, automated testing, and Git version control.

## Features

- Create and manage tasks.
- Assign task IDs.
- Mark tasks as completed.
- Retrieve completed tasks.
- Save and load tasks using JSON.
- Validate loaded task data.
- Handle missing files and invalid JSON.
- Log application events.
- Automated tests using pytest.

## Project Structure

```text
Task_Manager/
│
├── task_manager/
│   ├── __init__.py
│   ├── task.py
│   ├── manager.py
│   └── storage.py
│
├── tests/
│   ├── test_manager.py
│   └── test_storage.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.10+
- pytest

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

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

## Concepts Demonstrated

- Python classes and objects
- Object-oriented programming
- Dataclasses
- Type hints
- Python packages and relative imports
- List comprehensions
- JSON serialization and deserialization
- File handling and persistence
- Exception handling
- Data validation
- Logging
- Separation of concerns
- Automated testing with pytest
- Git branching, merging and version control

## Future Improvements

- SQLite database integration.
- Task deletion and editing.
- Command-line interface.
- Stronger task input validation.
- REST API using FastAPI.

## Author

**Gideon Amo Appau**

GitHub: [Amo-Gideon](https://github.com/Amo-Gideon)
