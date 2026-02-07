# Hackathon II - Phase 1: Interactive Todo CLI

This project is a professional Command Line Interface (CLI) application developed for Phase 1 of Hackathon II. It features a robust, interactive terminal interface and follows a clean, layered architectural pattern.

## Features

* **Interactive Terminal UI**: Utilizes a persistent loop-based menu for continuous task management.
* **Task CRUD Operations**: Supports adding, viewing, updating, and deleting tasks.
* **Explicit Status Control**: Dedicated functions to mark tasks as Complete or Incomplete.
* **Schema Validation**: Built with Pydantic to ensure data integrity across all layers.

## Architecture

The application is structured into four distinct layers to ensure separation of concerns and maintainability:

1. *CLI Layer*: Manages user input and terminal display logic.
2. *Service Layer*: Contains core business logic and task orchestration.
3. *Repository Layer*: Handles data persistence (In-Memory for Phase 1).
4. *Domain Models*: Defines the data structures using Pydantic models.

## Installation and Setup

1. *Clone the Repository*:
```bash
git clone https://github.com/AliGit2/Hackathon-II-Phase-1.git
cd Hackathon-II-Phase-1

```


2. *Configure Virtual Environment*:
```bash
python -m venv .venv
.\.venv\Scripts\activate

```


3. *Install Required Packages*:
```bash
pip install pydantic

```



## Usage

To launch the application, execute the following command from the root directory:

```bash
python main.py

```

## Application Menu

1. **Add Task**: Create a new task with a title and optional description.
2. **View All Tasks**: List all entries with their respective IDs and statuses.
3. **Update Task**: Edit the details of an existing task.
4. **Delete Task**: Remove a specific task from the system.
5. **Mark Task Complete**: Update task status to [Done].
6. **Mark Task Incomplete**: Update task status to [Pending].
7. **Exit**: Gracefully terminate the application.
