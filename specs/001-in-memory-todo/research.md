# Python 3.13 Best Practices for In-Memory Storage

- Use strict type hints; run type checks in CI
- Prefer Pydantic v2 for input validation
- Keep business logic pure; isolate I/O from services
- Use UTC datetimes for created/updated timestamps
- Favor dict/list structures for O(1) lookups and simple iteration
- Implement deterministic ID generation with monotonic counters
- Avoid shared mutable state across threads; single-threaded CLI scope
- Structure CLI with clear subparsers and explicit arguments
- Map custom exceptions to friendly error messages
- Optimize after measurement; readability first
- Manage environment via `uv`; pin Python to 3.13
- Maintain consistent terminology across docs and code

```python
from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, timezone

class Status(str, Enum):
    pending = "pending"
    completed = "completed"

class Todo(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1)
    description: Optional[str] = None
    status: Status = Status.pending
    created_at: datetime = datetime.now(timezone.utc)
    updated_at: Optional[datetime] = None
```
