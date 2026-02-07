# Implementation Tasks: In-Memory Todo CLI (Phase I)

**Feature**: 001-in-memory-todo  
**Branch**: todo-1  
**Status**: Planned  
**Scope**: In-Memory CLI with CRUD + Mark Complete

## Tasks

- [ ] TSK-001 Setup environment with `uv` and create `pyproject.toml` for Python 3.13
- [ ] TSK-002 Add `pydantic` dependency and verify import in a smoke script
- [ ] TSK-003 Implement `Status` enum and Pydantic `Todo`, `CreateTodoRequest`, `UpdateTodoRequest`
- [ ] TSK-004 Implement `InMemoryRepo` with dict storage and monotonic ID generation
- [ ] TSK-005 Implement `TodoService` with validation, repository orchestration, and error handling
- [ ] TSK-006 Implement CLI commands: add, view, update, complete, delete (argparse or Rich)
- [ ] TSK-007 Add edge-case handling: empty repo, invalid IDs, missing titles, no-op updates
- [ ] TSK-008 Write pytest tests for model, repository, service, CLI flows
- [ ] TSK-009 Standardize terminology across docs/code and add `contracts/` signatures
- [ ] TSK-010 Populate `quickstart.md` with setup, run, and test instructions

## Acceptance Checks

- [ ] All five features pass CLI tests
- [ ] Error messages are consistent and friendly
- [ ] Business logic isolated from CLI (no I/O in services)
- [ ] Status toggling updates `updated_at` timestamp
- [ ] Zero-refactor readiness for Phase II

## Feature Implementation Steps (Big 5)

### Add
- [ ] Define CLI `add` command with required `title` and optional `description`
- [ ] Service: validate title, construct `Todo`, call repo `add`
- [ ] Repo: assign next ID, persist in dict, set timestamps
- [ ] Tests: happy path and validation error for empty title

### View
- [ ] Define CLI `view` command with optional formatting flags
- [ ] Service: retrieve all tasks, apply ordering (by ID)
- [ ] Presentation: render status icons and index numbers
- [ ] Tests: empty repo message and populated list output

### Update
- [ ] Define CLI `update` with `id` and optional fields (title/description/status)
- [ ] Service: validate existence, apply partial update, bump `updated_at`
- [ ] Repo: persist changes; no-op detection
- [ ] Tests: update success, invalid ID, no-op warning

### Mark Complete
- [ ] Define CLI `complete` with `id`
- [ ] Service: toggle status pending⇄completed; set `updated_at`
- [ ] Repo: write back updated status
- [ ] Tests: toggle behavior and invalid ID

### Delete
- [ ] Define CLI `delete` with `id` and confirmation prompt
- [ ] Service: validate existence, call repo `delete`
- [ ] Repo: remove from dict; return boolean
- [ ] Tests: delete success, invalid ID, empty repo
