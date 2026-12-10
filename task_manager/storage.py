import json
from .task import Task

def save_tasks(tasks: list[Task], filename: str) -> None:
    data = [
        {
            "task_id": task.task_id,
            "name": task.name,
            "completed": task.completed
        }
        for task in tasks
    ]

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def load_tasks(filename: str) -> list[Task]:
    try:
        with open(filename, "r" ,encoding="utf-8") as file:
            data = json.load(file)

    except FileNotFoundError:
        print("File does not exist")
        return []

    except json.JSONDecodeError:
        print("Invalid JSON file")
        return []
    if not isinstance(data, list):
        print("Invalid data format")
        return []

    tasks = []
    required_keys = ["task_id", "name", "completed"]
    for item in data:
        if not isinstance(item, dict):
            print("Invalid task record")
            return []

        if not all(key in item for key in required_keys):
            print("Missing required task fields")
            return []    
        if not (
            type(item["task_id"]) is int
            and isinstance(item["name"], str)
            and type(item["completed"]) is bool
        ):
            print("Invalid task data types")
            return []
        task = Task(
            task_id=item["task_id"],
            name=item["name"],
            completed=item["completed"]
        )
        tasks.append(task)

    return tasks