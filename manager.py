from task import Task


class TaskManager:

    def __init__(self):
        self.tasks: list[Task] = []

    def add_task(self, name: str) -> None:
        task_id = len(self.tasks) + 1
        task = Task(task_id, name)
        self.tasks.append(task)

    def complete_task(self, task_id: int) -> bool:
        for task in self.tasks:
            if task.task_id == task_id:
                task.mark_completed()
                return True

        return False