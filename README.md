# Task Manager

A simple command-line task management application built with Python. This project demonstrates object-oriented programming, modular code organization, logging, automated testing, and Git version control.

## Features

- Create and manage tasks.
- Assign unique task IDs.
- Mark tasks as completed.
- Retrieve completed tasks.
- Log application events.
- Automated tests using pytest.

## Project Structure

```text
Task_Manager/
├── manager.py
├── task.py
├── tests/
│   └── test_manager.py
├── .gitignore
└── README.md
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

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

Install the testing dependency:

```bash
pip install pytest
```

## Running Tests

Run:

```bash
python -m pytest -v
```

## Concepts Demonstrated

- Python classes and objects
- Object-oriented programming
- Dataclasses
- Type hints
- List comprehensions
- Logging
- Automated testing with pytest
- Git branching and merging

## Future Improvements

- Persistent task storage using JSON.
- Task deletion and editing.
- Command-line interface.
- Better input validation.
- Database integration.

## Author

**Gideon Amo Appau**

GitHub: [Amo-Gideon](https://github.com/Amo-Gideon)