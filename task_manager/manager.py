from .task import Task
from .storage import save_tasks, load_tasks
import logging
logging.basicConfig(
    filename ="app.log",
    level=logging.INFO,
    format = "%(levelname)s - %(message)s"
)

class TaskManager:

    def __init__(self):
        self.tasks: list[Task] = []

    def add_task(self, name: str) -> None:
        task_id = len(self.tasks) + 1
        task = Task(task_id, name)
        self.tasks.append(task)
        logging.info(f"Task created: {task.name}")

    def complete_task(self, task_id: int) -> bool:
        for task in self.tasks:
            if task.task_id == task_id:
                task.mark_completed()
                return True

        logging.error(f"Task {task_id} not found")
        return False
    
    def get_completed_tasks(self) -> list[Task]:
        return [task for task in self.tasks if task.completed]
    

    def save(self, filename: str) -> None:
        save_tasks(self.tasks, filename)
    


    def load(self, filename: str)-> None:
        self.tasks = load_tasks(filename)
        

