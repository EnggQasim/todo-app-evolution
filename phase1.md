# Phase I: In-Memory Console Todo App

**Status**: Complete ✅ | **Tests**: 68 passing

## Overview

A command-line todo application with in-memory storage. Built with Python 3.13+ using clean architecture patterns.

## Features

- Add tasks with title and optional description
- View all tasks with completion status
- Update task title and description
- Toggle task completion (mark complete/incomplete)
- Delete tasks with confirmation
- Menu-driven navigation

## Prerequisites

- Python 3.13+
- [UV](https://docs.astral.sh/uv/) package manager

### Install UV

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Quick Start

```bash
# Navigate to project root
cd 02_to_do_hackathon

# Install dependencies
uv sync

# Run the application
uv run python -m todo.main

# Or use the script alias
uv run todo
```

## Usage

### Main Menu

```
╔════════════════════════════════════╗
║         TODO APP - MAIN MENU       ║
╠════════════════════════════════════╣
║  1. Add Task                       ║
║  2. View Tasks                     ║
║  3. Update Task                    ║
║  4. Mark Complete/Incomplete       ║
║  5. Delete Task                    ║
║  6. Exit                           ║
╚════════════════════════════════════╝
```

### Operations

| Option | Action | Description |
|--------|--------|-------------|
| 1 | Add Task | Enter title (required) and description (optional) |
| 2 | View Tasks | Display all tasks with status `[ ]` or `[x]` |
| 3 | Update Task | Modify title or description by task ID |
| 4 | Toggle | Mark task complete or incomplete by ID |
| 5 | Delete | Remove task by ID (with confirmation) |
| 6 | Exit | Quit the application |

### Example Session

```bash
$ uv run todo

# Add a task
> 1
Enter task title: Buy groceries
Enter description (optional): Milk, eggs, bread
✓ Task created with ID: 1

# View tasks
> 2
📋 YOUR TASKS
--------------------------------------------------
[ ] 1. Buy groceries
      └─ Milk, eggs, bread
      └─ Created: 2025-12-12 10:30
--------------------------------------------------
Total: 1 tasks | Completed: 0 | Pending: 1

# Mark complete
> 4
Enter task ID: 1
✓ Task marked as complete

# Exit
> 6
Goodbye!
```

## Running Tests

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run specific test file
uv run pytest tests/test_models.py -v

# Run with coverage
uv run pytest --cov=src/todo
```

### Test Results

```
============================= test session starts ==============================
collected 68 items

tests/test_models.py ...................... [32%]
tests/test_services.py ........................ [67%]
tests/test_storage.py .................... [100%]

============================== 68 passed in 0.03s ==============================
```

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     CLI Layer                           │
│                    (cli.py)                             │
│         Menu display, input handling, output            │
└─────────────────────┬───────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────┐
│                  Service Layer                          │
│                 (services.py)                           │
│      Business logic, validation, OperationResult        │
└─────────────────────┬───────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────┐
│                  Storage Layer                          │
│                 (storage.py)                            │
│         CRUD operations, ID generation, queries         │
└─────────────────────┬───────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────┐
│                   Model Layer                           │
│                  (models.py)                            │
│          Task dataclass, validation, display            │
└─────────────────────────────────────────────────────────┘
```

## Project Files

```
src/todo/
├── __init__.py      # Package marker (v0.1.0)
├── models.py        # Task dataclass
├── storage.py       # In-memory TaskStorage
├── services.py      # TaskService + OperationResult
├── cli.py           # TodoCLI console interface
└── main.py          # Entry point

tests/
├── test_models.py   # 21 tests
├── test_storage.py  # 22 tests
└── test_services.py # 25 tests
```

## Task Entity

```python
@dataclass
class Task:
    id: int                    # Auto-generated, positive integer
    title: str                 # Required, 1-200 characters
    description: Optional[str] # Optional, 0-1000 characters
    completed: bool            # Default: False
    created_at: datetime       # Auto-generated
    updated_at: datetime       # Auto-updated on changes
```

## Validation Rules

- Title: Required, 1-200 characters
- Description: Optional, max 1000 characters
- IDs: Auto-generated, never reused after deletion

## Limitations

- **No persistence**: Data is lost when the app closes
- **Single user**: No authentication
- **Local only**: No network/API access

These limitations are addressed in Phase II.

## Next Phase

See [phase2.md](./phase2.md) for the full-stack web application with:
- User authentication (JWT)
- PostgreSQL database persistence
- Next.js web frontend
- REST API
