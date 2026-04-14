from typing import List
from models import Task
from repositories import TaskRepository


class TaskService:
    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def create_task(self, title: str) -> Task:
        clean_title = title.strip()

        if not clean_title:
            raise ValueError("Task title cannot be empty.")

        if len(clean_title) < 3:
            raise ValueError("Task title must be at least 3 characters long.")

        return self.repository.add(clean_title)

    def list_tasks(self) -> List[Task]:
        return self.repository.get_all()

    def complete_task(self, task_id: int) -> Task:
        task = self.repository.get_by_id(task_id)

        if task is None:
            raise ValueError(f"Task with id {task_id} was not found.")

        if task.done:
            raise ValueError("Task already completed.")

        task.done = True
        return task