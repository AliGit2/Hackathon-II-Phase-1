from __future__ import annotations
from typing import Dict, List
from datetime import datetime, timezone
from .models import Todo, CreateTodoRequest, UpdateTodoRequest, Status
from .errors import TaskNotFoundError

class InMemoryRepo:
    def __init__(self) -> None:
        self._items: Dict[int, Todo] = {}
        self._next_id: int = 1

    def add(self, req: CreateTodoRequest) -> Todo:
        todo = Todo(
            id=self._next_id,
            title=req.title,
            description=req.description,
            status=Status.pending,
            created_at=datetime.now(timezone.utc),
            updated_at=None,
        )
        self._items[self._next_id] = todo
        self._next_id += 1
        return todo

    def list(self) -> List[Todo]:
        return [self._items[k] for k in sorted(self._items.keys())]

    def get(self, task_id: int) -> Todo:
        todo = self._items.get(task_id)
        if not todo:
            raise TaskNotFoundError(f"Task with id {task_id} not found")
        return todo

    def update(self, task_id: int, req: UpdateTodoRequest) -> Todo:
        todo = self.get(task_id)
        data = todo.model_dump()
        changed = False
        if req.title is not None and req.title != data["title"]:
            data["title"] = req.title
            changed = True
        if req.description is not None and req.description != data["description"]:
            data["description"] = req.description
            changed = True
        if req.status is not None and req.status != data["status"]:
            data["status"] = req.status
            changed = True
        if changed:
            data["updated_at"] = datetime.now(timezone.utc)
            todo = Todo(**data)
            self._items[task_id] = todo
        return self._items[task_id]

    def toggle_status(self, task_id: int) -> Todo:
        todo = self.get(task_id)
        new_status = Status.completed if todo.status == Status.pending else Status.pending
        updated = todo.model_copy(update={"status": new_status, "updated_at": datetime.now(timezone.utc)})
        self._items[task_id] = updated
        return updated

    def delete(self, task_id: int) -> bool:
        if task_id not in self._items:
            raise TaskNotFoundError(f"Task with id {task_id} not found")
        del self._items[task_id]
        return True
