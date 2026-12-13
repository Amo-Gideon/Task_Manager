from dataclasses import dataclass


@dataclass
class Task:
    task_id: int
    name: str
    completed: bool = False
    description: str | None = None

    def mark_completed(self) -> None:
        self.completed = True