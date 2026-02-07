# /sp.plan: Phase I - Full In-Memory Todo CLI

**Architecture Vision:**
A modular, service-oriented CLI application. Business logic is isolated from the terminal I/O to ensure a seamless transition to FastAPI in Phase II.

**Core Architecture Components:**
- **Entry Point:** `main.py` -> Manages the application lifecycle and UV environment check.
- **Domain Model:** `models.py` -> Pydantic `Todo` schema (ID, Title, Description, Status, Timestamps).
- **Data Access:** `repository.py` -> `InMemoryRepo` class using a Python `dict` for O(1) lookups.
- **Business Logic:** `service.py` -> `TodoService` handling CRUD logic, validation, and error states.
- **Interface:** `cli.py` -> Clean command loop with formatted output (using `Rich` or standard f-strings).

**Implementation Roadmap:**

1. **Environment Setup**
   - Initialize project with `uv init`.
   - Configure `pyproject.toml` for Python 3.13.
   - Add dependencies: `pydantic`.

2. **Model & Repository Development**
   - Create `Todo` schema with auto-incrementing IDs.
   - Implement `add_task` and `get_all_tasks` logic.

3. **Feature Implementation (The Big 5)**
   - **ADD:** Validate title presence and store.
   - **VIEW:** List all tasks with index numbers and status icons.
   - **UPDATE:** Modify title/description of existing tasks by ID.
   - **MARK COMPLETE:** Toggle `is_completed` boolean.
   - **DELETE:** Remove task from memory by ID with confirmation.

4. **Refinement & Testing**
   - Implement basic error handling for "Task Not Found".
   - Create a `tests/` directory and add `pytest` scripts for logic validation.
