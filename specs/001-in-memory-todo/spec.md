# Feature Specification: In-Memory Todo CLI

**Object**: In-Memory Todo CLI  
**Dependencies**: Python 3.13, UV, Pydantic v2  
**Phase**: Phase I (In-Memory Console)

**Feature Branch**: `[001-in-memory-todo]`  
**Created**: 2026-02-08  
**Status**: Draft  
**Input**: User description: "Phase I In-Memory Todo CLI with CRUD and mark complete"

## User Scenarios & Testing

### User Story 1 - Add Task (Priority: P1)

User adds a new task with a title and optional description; system assigns a unique ID.

**Why this priority**: Enables initial data creation and validates core flow.

**Independent Test**: Run CLI add command; verify returned ID and stored fields.

**Acceptance Scenarios**:

1. Given empty repository, When user adds "Buy milk", Then task with ID=1 exists with status "pending"
2. Given existing tasks, When user adds "Read", Then new task ID increments and persists

---

### User Story 2 - View Tasks (Priority: P2)

User lists all tasks with status icons and index numbers.

**Why this priority**: Primary read path and feedback loop.

**Independent Test**: Run CLI view; verify formatted list shows all tasks and statuses.

**Acceptance Scenarios**:

1. Given tasks exist, When user views, Then all tasks display with correct status icons
2. Given no tasks, When user views, Then output states "No tasks"

---

### User Story 3 - Update Task (Priority: P3)

User edits title and/or description of a task by ID.

**Why this priority**: Enables correction and iteration without recreation.

**Independent Test**: Run CLI update; verify persisted changes and timestamps.

**Acceptance Scenarios**:

1. Given task ID=1, When update title "Buy oat milk", Then task reflects new title
2. Given invalid ID, When update invoked, Then error "TaskNotFoundError" is shown

---

### User Story 4 - Mark Complete (Priority: P4)

User toggles completion status of a task.

**Why this priority**: Tracks progress and completion.

**Independent Test**: Run CLI complete; verify status toggles and timestamp updates.

**Acceptance Scenarios**:

1. Given task status pending, When mark complete, Then status becomes completed
2. Given task status completed, When mark complete again, Then status toggles back to pending

---

### User Story 5 - Delete Task (Priority: P5)

User deletes a task by ID with confirmation.

**Why this priority**: Maintains clean state and removes obsolete items.

**Independent Test**: Run CLI delete; verify removal and subsequent view excludes the task.

**Acceptance Scenarios**:

1. Given task ID=1, When delete confirms "y", Then task disappears from repository
2. Given invalid ID, When delete invoked, Then error "TaskNotFoundError" is shown

### Edge Cases

- Add without title returns validation error
- Update with no changes is a no-op and warns user
- Delete on empty repository yields friendly message
- Mark complete on nonexistent ID raises TaskNotFoundError

## Requirements

### Functional Requirements

- **FR-001**: System MUST allow users to add tasks with title and optional description
- **FR-002**: System MUST list all tasks with status icons and index numbers
- **FR-003**: System MUST update task title and/or description by ID
- **FR-004**: System MUST toggle completion status on tasks
- **FR-005**: System MUST delete tasks by ID with confirmation
- **FR-006**: System MUST validate inputs using Pydantic models
- **FR-007**: System MUST handle TaskNotFoundError for invalid IDs

### Key Entities

- **Todo**: id (int), title (str), description (Optional[str]), status (pending|completed), created_at (datetime), updated_at (Optional[datetime])

## Implementation Plan

1. Environment Setup
- Initialize with `uv`; create pyproject for Python 3.13
- Add dependency: pydantic

2. Domain Model
- Implement Pydantic `Todo`, `CreateTodoRequest`, `UpdateTodoRequest` with status enum
- Ensure UTC timestamps and validation rules

3. Repository
- Implement `InMemoryRepo` with dict storage and monotonic ID generation
- Provide CRUD operations: add, view/list, update, delete, toggle status

4. Service Layer
- Implement `TodoService` orchestrating validation, repository calls, and errors
- Raise custom exceptions (e.g., TaskNotFoundError)

5. CLI Interface
- Implement commands: add, view, update, complete, delete
- Use argparse or Rich for formatting; isolate I/O from services

6. Testing
- Add pytest-based tests for model, repository, service, and CLI flows
- Cover edge cases and error paths

## Success Criteria

### Measurable Outcomes

- **SC-001**: All five features verified via CLI tests
- **SC-002**: Add/view/update/delete/complete operations execute under 200ms locally (p95)
- **SC-003**: Zero-refactor transition readiness: business logic isolated from CLI
