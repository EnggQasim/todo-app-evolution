# Quickstart Guide: In-Memory Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2025-12-12
**Purpose**: Integration guide for developers implementing or testing the feature

## Prerequisites

- Python 3.13+
- UV package manager installed
- Terminal with UTF-8 support

## Installation

```bash
# Clone and navigate to project
cd 02_to_do_hackathon

# Install dependencies (dev only - pytest)
uv sync

# Verify installation
uv run python -c "from todo import __version__; print(f'Todo App v{__version__}')"
```

## Running the Application

```bash
# Start the todo app
uv run python -m todo.main
```

## Quick Demo Workflow

### 1. Add a Task

```
Enter choice (1-6): 1

=== ADD TASK ===
Enter task title (or 0 to cancel): Buy groceries
Enter description (optional, press Enter to skip): Milk, eggs, bread

✓ Task created successfully!
  ID: 1
  Title: Buy groceries
```

### 2. View Tasks

```
Enter choice (1-6): 2

=== TASK LIST ===
Total: 1 task(s)

[ ] 1. Buy groceries
```

### 3. Mark Complete

```
Enter choice (1-6): 4

=== MARK COMPLETE/INCOMPLETE ===
Current tasks:
[ ] 1. Buy groceries

Enter task ID to toggle (or 0 to cancel): 1

✓ Task marked as complete!
  [x] 1. Buy groceries
```

### 4. Update Task

```
Enter choice (1-6): 3

=== UPDATE TASK ===
Current tasks:
[x] 1. Buy groceries

Enter task ID to update (or 0 to cancel): 1
Current title: Buy groceries
Enter new title (or press Enter to keep current): Buy weekly groceries
Current description: Milk, eggs, bread
Enter new description (or press Enter to keep current):

✓ Task updated successfully!
  ID: 1
  Title: Buy weekly groceries
```

### 5. Delete Task

```
Enter choice (1-6): 5

=== DELETE TASK ===
Current tasks:
[x] 1. Buy weekly groceries

Enter task ID to delete (or 0 to cancel): 1

Are you sure you want to delete this task?
  [x] 1. Buy weekly groceries

Type 'yes' to confirm (or anything else to cancel): yes

✓ Task deleted successfully!
```

### 6. Exit

```
Enter choice (1-6): 6

Thank you for using Todo App. Goodbye!
```

---

## Running Tests

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run specific test file
uv run pytest tests/test_models.py

# Run with coverage (if coverage installed)
uv run pytest --cov=src/todo
```

### Expected Test Results

```
tests/test_models.py ............ [40%]
tests/test_storage.py ........... [70%]
tests/test_services.py .......... [100%]

===================== 68 passed in 0.5s =====================
```

---

## Project Structure

```
02_to_do_hackathon/
├── src/
│   └── todo/
│       ├── __init__.py      # Package version
│       ├── models.py        # Task dataclass
│       ├── storage.py       # In-memory TaskStorage
│       ├── services.py      # TaskService business logic
│       ├── cli.py           # TodoCLI console interface
│       └── main.py          # Entry point
├── tests/
│   ├── test_models.py       # Model unit tests
│   ├── test_storage.py      # Storage unit tests
│   └── test_services.py     # Service unit tests
├── specs/
│   └── 001-console-todo-app/
│       ├── spec.md          # Feature specification
│       ├── plan.md          # Implementation plan
│       ├── research.md      # Technical decisions
│       ├── data-model.md    # Entity definitions
│       ├── quickstart.md    # This file
│       └── contracts/
│           └── cli-interface.md
└── pyproject.toml           # UV project config
```

---

## Architecture Overview

```
┌─────────────┐
│   main.py   │  Entry point
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   cli.py    │  Console interface (menus, I/O)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ services.py │  Business logic (validation, operations)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ storage.py  │  Data access (CRUD, ID generation)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  models.py  │  Domain entities (Task dataclass)
└─────────────┘
```

---

## Common Integration Patterns

### Using the Service Layer Programmatically

```python
from todo.services import TaskService

# Create service instance
service = TaskService()

# Add a task
result = service.add_task("Buy milk", "From the grocery store")
if result.success:
    print(f"Created task {result.task.id}")

# Get all tasks
tasks = service.get_all_tasks()
for task in tasks:
    print(f"{task.status_display} {task.id}. {task.title}")

# Toggle completion
result = service.toggle_complete(1)
if result.success:
    print(f"Task is now {'complete' if result.task.completed else 'incomplete'}")

# Delete a task
result = service.delete_task(1)
print(result.message)
```

### Direct Storage Access (for testing)

```python
from todo.storage import TaskStorage

# Create storage instance
storage = TaskStorage()

# Add tasks directly
task1 = storage.add("Task 1")
task2 = storage.add("Task 2", "With description")

# Query tasks
all_tasks = storage.get_all()
task = storage.get(1)
count = storage.count()

# Modify tasks
storage.toggle_complete(1)
storage.update(1, title="Updated title")
storage.delete(1)

# Reset for testing
storage.clear()
```

---

## Troubleshooting

### Issue: Unicode characters not displaying

**Cause**: Terminal doesn't support UTF-8

**Solution**:
```bash
# Check terminal encoding
echo $LANG

# Set UTF-8 if needed
export LANG=en_US.UTF-8
```

### Issue: ModuleNotFoundError

**Cause**: Package not installed in development mode

**Solution**:
```bash
uv sync
```

### Issue: Tests failing

**Cause**: Changes to code breaking existing tests

**Solution**:
```bash
# Run tests with verbose output to see failures
uv run pytest -v

# Run specific failing test
uv run pytest tests/test_models.py::TestTaskCreation -v
```

---

## Next Steps

After completing Phase I, the application will evolve through:

- **Phase II**: Full-stack web app with Next.js frontend and FastAPI backend
- **Phase III**: AI chatbot integration with OpenAI Agents SDK
- **Phase IV**: Local Kubernetes deployment with Minikube
- **Phase V**: Cloud deployment on Digital Ocean with Kafka and Dapr

See the main project documentation for phase transition guides.
