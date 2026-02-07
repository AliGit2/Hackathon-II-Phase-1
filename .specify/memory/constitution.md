# /sp.constitution: AI-NATIVE TODO ECOSYSTEM (PHASES I-V)

## [SECTION 1: MISSION & ARCHITECTURAL VISION]
Act as a Senior Software Architect. Build a scalable Todo Ecosystem evolving from In-Memory Python to Cloud-Native AI-agentic systems.

**Core Directive:** Use Strategy/Repository patterns in Phase I so logic remains unchanged when moving to FastAPI/SQLModel in Phase II.

## [SECTION 2: PHASE-SPECIFIC GUARDRAILS]
### PHASE I: IN-MEMORY CONSOLE
- Stack: Python 3.12+, Claude Code, Spec-Kit Plus.
- Logic: `TodoManager` class for CRUD.
- State: `InMemoryRepository` to simulate DB.
- I/O: Clean CLI loop using `argparse` or `rich`.

## [SECTION 3: TECHNICAL STANDARDS]
- Strict Typing: Mandatory Type Hints.
- Validation: Use Pydantic models.
- Spec-Kit: Every file must start with Object/Dependencies/Phase headers.
- Error Handling: Custom exceptions only (e.g., TaskNotFoundError).

## [SECTION 4: SUCCESS CRITERIA]
- Zero-refactor transition: Core logic moves to Web/Cloud without code changes.
- Agent Readiness: Schema is MCP SDK compatible.
