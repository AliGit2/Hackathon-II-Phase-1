from __future__ import annotations
from typing import List, Optional
from .models import Todo, CreateTodoRequest, UpdateTodoRequest
from .repository import InMemoryRepo

class TodoService:
    def __init__(self, repo: InMemoryRepo) -> None:
        self.repo = repo

    def add_task(self, title: str, description: Optional[str] = None) -> Todo:
        req = CreateTodoRequest(title=title, description=description)
        return self.repo.add(req)

    def list_tasks(self) -> List[Todo]:
        return self.repo.list()

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None, status: Optional[str] = None) -> Todo:
        payload = {}
        if title is not None:
            payload["title"] = title
        if description is not None:
            payload["description"] = description
        if status is not None:
            payload["status"] = status
        req = UpdateTodoRequest(**payload) if payload else UpdateTodoRequest()
        return self.repo.update(task_id, req)

    def toggle_task(self, task_id: int) -> Todo:
        return self.repo.toggle_status(task_id)

    def delete_task(self, task_id: int) -> bool:
        return self.repo.delete(task_id)
