from dataclasses import dataclass


@dataclass
class Task:
    task_id: int
    name: str
    completed: bool = False

    def mark_completed(self) -> None:
        self.completed = True