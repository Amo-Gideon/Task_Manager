from .task import Task
from database import (
    add_task as db_add_task,
    get_tasks as db_get_tasks,
    update_task as db_update_task,
    delete_task as db_delete_task
)
import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(levelname)s - %(message)s"
)


class TaskManager:

    def add_task(self, name: str) -> int:
        task_id = db_add_task(name)
        logging.info(f"Task created: ID={task_id}, Name={name}")
        return task_id

    def update_task(self, task_id: int, completed: bool) -> bool:
        check = db_update_task(task_id, completed)

        if check:
            logging.info(f"Task {task_id} successfully updated")
        else:
            logging.error(f"Task {task_id} not found")

        return check

    def get_tasks(self) -> list[Task]:
        rows = db_get_tasks()

        tasks = []
        for row in rows:
            task_id, name, completed = row
            task = Task(task_id, name, bool(completed))
            tasks.append(task)

        return tasks

    def delete_task(self, task_id: int) -> bool:
        check = db_delete_task(task_id)

        if check:
            logging.info(f"Task {task_id} successfully deleted")
        else:
            logging.error(f"Task {task_id} not found")

        return check
