# Research: In-Memory Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2025-12-12
**Purpose**: Document technical decisions and resolve unknowns from Technical Context

## Research Tasks

### 1. Python Data Model Approach

**Question**: What is the best approach for the Task data model in Python 3.13+?

**Decision**: Use `@dataclass` from the standard library

**Rationale**:
- Built into Python 3.7+, no external dependencies
- Provides `__init__`, `__repr__`, `__eq__` automatically
- Supports type hints and default values
- Field validation can be added in `__post_init__`
- Simple and readable code

**Alternatives Considered**:
| Option | Pros | Cons | Why Rejected |
|--------|------|------|--------------|
| Pydantic | Powerful validation, JSON serialization | External dependency | Phase I requires no deps |
| attrs | More features than dataclass | External dependency | Phase I requires no deps |
| Plain dict | Zero overhead | No type safety, verbose | Less maintainable |
| NamedTuple | Immutable, hashable | Immutable (tasks need updates) | Tasks must be mutable |

---

### 2. In-Memory Storage Strategy

**Question**: How to store tasks in memory with efficient CRUD operations?

**Decision**: Use Python `dict[int, Task]` with auto-incrementing ID counter

**Rationale**:
- O(1) lookup by ID for get, update, delete
- O(n) for list all (acceptable for Phase I scale)
- Simple implementation with `_next_id` counter
- Built-in, no dependencies

**Alternatives Considered**:
| Option | Pros | Cons | Why Rejected |
|--------|------|------|--------------|
| List | Simple, ordered | O(n) lookup by ID | Performance for get/update/delete |
| SQLite in-memory | SQL queries, persistence option | External complexity | Over-engineered for Phase I |
| shelve | Built-in persistence | File-based, not pure in-memory | Against Phase I requirements |

---

### 3. CLI Framework Choice

**Question**: What framework to use for the console interface?

**Decision**: Use built-in `input()` function with custom menu loop

**Rationale**:
- No external dependencies
- Full control over menu display and navigation
- Simple for menu-driven interface
- Easy to test (can mock input/print)

**Alternatives Considered**:
| Option | Pros | Cons | Why Rejected |
|--------|------|------|--------------|
| Click | Declarative, well-documented | External dependency | Phase I requires no deps |
| Typer | Modern, type hints | External dependency | Phase I requires no deps |
| argparse | Built-in, powerful | Designed for args, not menus | Poor fit for menu-driven UX |
| Rich | Beautiful output | External dependency | Phase I requires no deps |

---

### 4. Input Validation Strategy

**Question**: How to validate user input safely?

**Decision**: Multi-layer validation approach

**Implementation**:
1. **Model Layer**: Validate in `Task.__post_init__()` for title/description constraints
2. **Service Layer**: Validate business rules, return `OperationResult` with success/failure
3. **CLI Layer**: Parse input types (int for ID), catch exceptions, display user-friendly errors

**Error Messages**:
- Empty title: "Title cannot be empty"
- Title too long: "Title cannot exceed 200 characters"
- Invalid ID format: "Please enter a valid number"
- Task not found: "Task with ID {id} not found"

---

### 5. Testing Strategy

**Question**: How to structure tests for maximum coverage and maintainability?

**Decision**: Layer-based testing with pytest

**Test Organization**:
```
tests/
├── test_models.py      # Task class tests (creation, validation, methods)
├── test_storage.py     # TaskStorage CRUD tests
└── test_services.py    # TaskService business logic tests
```

**Coverage Goals**:
- All acceptance scenarios from spec
- All edge cases from spec
- Positive and negative test cases
- Each public method tested

**Testing Patterns**:
- Use pytest fixtures for common setup
- Use pytest.raises for exception testing
- Descriptive test names (`test_create_task_empty_title_raises_error`)
- Test classes group related tests

---

### 6. Error Handling Pattern

**Question**: How to propagate errors from service layer to CLI?

**Decision**: Use `OperationResult` dataclass pattern

**Implementation**:
```python
@dataclass
class OperationResult:
    success: bool
    message: str
    task: Optional[Task] = None
```

**Rationale**:
- Explicit success/failure status
- Human-readable message for display
- Optional task data for successful operations
- No exceptions for expected failures (not found, validation)
- Exceptions only for unexpected errors

---

### 7. Menu UX Design

**Question**: How to design an intuitive menu interface?

**Decision**: Numbered menu with visual separators

**Design**:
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

**UX Decisions**:
- Box-drawing characters for visual appeal
- Status indicators: `[x]` complete, `[ ]` incomplete
- Confirmation for destructive actions (delete)
- Return to menu after each operation
- Cancel option with "0" or "back"

---

## Resolved Unknowns Summary

| Unknown | Resolution |
|---------|------------|
| Data model | Python dataclass |
| Storage | dict with int keys |
| CLI framework | Built-in input() |
| Validation | Multi-layer approach |
| Testing | pytest with layer-based tests |
| Error handling | OperationResult pattern |
| Menu design | Box-drawing numbered menu |

## Dependencies

**Runtime**: None (standard library only)
**Development**: pytest>=9.0.2 (dev dependency)

## Constraints Confirmed

- In-memory only (no file I/O)
- Single user
- Python 3.13+
- UV package manager
- No external runtime dependencies
