# Data Model: In-Memory Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2025-12-12
**Source**: [spec.md](./spec.md) Key Entities section

## Entities

### Task

A todo item representing something the user needs to do.

#### Attributes

| Attribute | Type | Constraints | Description |
|-----------|------|-------------|-------------|
| `id` | `int` | Primary key, auto-generated, positive, immutable | Unique identifier |
| `title` | `str` | Required, 1-200 characters, non-empty | Short description of the task |
| `description` | `Optional[str]` | Optional, 0-1000 characters | Detailed information |
| `completed` | `bool` | Default: `False` | Whether the task is done |
| `created_at` | `datetime` | Auto-generated, immutable | Creation timestamp |
| `updated_at` | `datetime` | Auto-updated on changes | Last modification timestamp |

#### Validation Rules

| Rule | Validation | Error Message |
|------|------------|---------------|
| VR-001 | `title` is not None and not empty after strip | "Title cannot be empty" |
| VR-002 | `len(title) <= 200` | "Title cannot exceed 200 characters" |
| VR-003 | `description is None or len(description) <= 1000` | "Description cannot exceed 1000 characters" |
| VR-004 | `id > 0` (when assigned) | "Invalid task ID" |

#### State Transitions

```
┌─────────────┐    toggle()     ┌─────────────┐
│  Incomplete │ ◄────────────►  │  Complete   │
│ completed=  │                 │ completed=  │
│   False     │                 │   True      │
└─────────────┘                 └─────────────┘
```

**Allowed Transitions**:
- `Incomplete → Complete`: via `mark_complete()` or `toggle_complete()`
- `Complete → Incomplete`: via `mark_incomplete()` or `toggle_complete()`

#### Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `mark_complete()` | - | `None` | Set `completed=True`, update `updated_at` |
| `mark_incomplete()` | - | `None` | Set `completed=False`, update `updated_at` |
| `toggle_complete()` | - | `None` | Flip `completed` status, update `updated_at` |
| `update()` | `title: Optional[str]`, `description: Optional[str]` | `None` | Update fields if provided, update `updated_at` |
| `status_display` | - | `str` | Property: `"[x]"` if complete, `"[ ]"` if not |
| `__str__()` | - | `str` | `"{status} {id}. {title}"` |

---

### OperationResult

Result of a service operation (not persisted).

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `success` | `bool` | Whether the operation succeeded |
| `message` | `str` | Human-readable message |
| `task` | `Optional[Task]` | The affected task (if applicable) |

---

## Storage

### TaskStorage

In-memory storage for Task objects.

#### Internal State

| Attribute | Type | Description |
|-----------|------|-------------|
| `_tasks` | `dict[int, Task]` | Task storage keyed by ID |
| `_next_id` | `int` | Next available ID (starts at 1) |

#### Operations

| Operation | Parameters | Returns | Description |
|-----------|------------|---------|-------------|
| `add()` | `title: str`, `description: Optional[str]` | `Task` | Create and store new task |
| `get()` | `task_id: int` | `Optional[Task]` | Retrieve task by ID |
| `get_all()` | - | `list[Task]` | All tasks ordered by ID |
| `update()` | `task_id: int`, `title: Optional[str]`, `description: Optional[str]` | `Optional[Task]` | Update task fields |
| `delete()` | `task_id: int` | `Optional[Task]` | Remove and return task |
| `toggle_complete()` | `task_id: int` | `Optional[Task]` | Toggle task status |
| `count()` | - | `int` | Number of tasks |
| `clear()` | - | `None` | Remove all tasks, reset ID counter |

---

## Relationships

```
┌─────────────────┐         ┌─────────────────┐
│   TaskStorage   │ 1     * │      Task       │
│                 │─────────│                 │
│  _tasks: dict   │         │  id, title...   │
│  _next_id: int  │         │                 │
└─────────────────┘         └─────────────────┘
```

- One `TaskStorage` contains zero or more `Task` instances
- Each `Task` has a unique `id` within its storage
- IDs are not reused after deletion (monotonically increasing)

---

## Data Flow

### Add Task
```
User Input → CLI → TaskService.add_task() → TaskStorage.add() → Task.__init__() → Stored
```

### View Tasks
```
CLI → TaskService.get_all_tasks() → TaskStorage.get_all() → [Task, ...] → Display
```

### Update Task
```
User Input → CLI → TaskService.update_task(id) → TaskStorage.update() → Task.update() → Updated
```

### Toggle Complete
```
User Input → CLI → TaskService.toggle_complete(id) → TaskStorage.toggle_complete() → Task.toggle_complete() → Updated
```

### Delete Task
```
User Input → CLI (confirm) → TaskService.delete_task(id) → TaskStorage.delete() → Removed
```

---

## Implementation Notes

1. **ID Generation**: IDs start at 1 and increment. Even after deletion, IDs are never reused.

2. **Timestamps**: Use `datetime.now()` for simplicity. In Phase II, consider UTC.

3. **Validation Location**:
   - Model: field constraints (length, empty)
   - Storage: ID existence
   - Service: business rules, user-friendly messages

4. **Immutability**: `id` and `created_at` are set once at creation and never change.

5. **Ordering**: `get_all()` returns tasks sorted by `id` ascending.
