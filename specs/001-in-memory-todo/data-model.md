# Data Model: Pydantic Schemas

```python
from __future__ import annotations
from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field

class Status(str, Enum):
    pending = "pending"
    completed = "completed"

class Todo(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1)
    description: Optional[str] = None
    status: Status = Status.pending
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

class CreateTodoRequest(BaseModel):
    title: str = Field(min_length=1)
    description: Optional[str] = None

class UpdateTodoRequest(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[Status] = None
```
