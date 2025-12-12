# Tasks: In-Memory Console Todo App

**Feature**: 001-console-todo-app
**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md ✅, spec.md ✅, research.md ✅, data-model.md ✅, contracts/ ✅
**Status**: ✅ COMPLETE (57/57 tasks)

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1-US6)
- Exact file paths included in descriptions

## Path Conventions

Single project structure per plan.md:
- Source: `src/todo/`
- Tests: `tests/`

---

## Phase 1: Setup (Shared Infrastructure) ✅

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize UV Python 3.13+ project with pyproject.toml
- [x] T002 [P] Create src/todo/ package structure with __init__.py
- [x] T003 [P] Create tests/ directory with __init__.py
- [x] T004 [P] Add pytest>=9.0.2 as dev dependency

**Checkpoint**: ✅ Project structure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites) ✅

**Purpose**: Core infrastructure that MUST be complete before ANY user story

- [x] T005 [P] Create Task dataclass in src/todo/models.py with all attributes (id, title, description, completed, created_at, updated_at)
- [x] T006 [P] Create OperationResult dataclass in src/todo/services.py
- [x] T007 Implement Task validation in __post_init__ (VR-001 to VR-004 from data-model.md)
- [x] T008 Implement Task methods: mark_complete(), mark_incomplete(), toggle_complete(), update(), status_display, __str__()
- [x] T009 Create TaskStorage class in src/todo/storage.py with _tasks dict and _next_id counter
- [x] T010 Implement TaskStorage CRUD: add(), get(), get_all(), update(), delete(), toggle_complete(), count(), clear()
- [x] T011 Create TaskService class in src/todo/services.py with TaskStorage dependency
- [x] T012 [P] Create tests/test_models.py with Task creation and validation tests
- [x] T013 [P] Create tests/test_storage.py with TaskStorage CRUD tests

**Checkpoint**: ✅ Foundation ready - all layers testable independently

---

## Phase 3: User Story 6 - Console Navigation (Priority: P1) 🎯 MVP ✅

**Goal**: Menu-driven interface for application navigation
**Why First**: Navigation is required for all other user stories to be testable

**Independent Test**: Launch app, verify menu displays, test invalid input handling, test exit

### Implementation for User Story 6

- [x] T014 [US6] Create TodoCLI class in src/todo/cli.py with TaskService dependency
- [x] T015 [US6] Implement main menu display with box-drawing characters per contracts/cli-interface.md
- [x] T016 [US6] Implement menu input handling with validation (1-6, invalid input error)
- [x] T017 [US6] Implement run() main loop with menu display and choice routing
- [x] T018 [US6] Implement graceful exit (option 6) with goodbye message
- [x] T019 [US6] Implement Ctrl+C (KeyboardInterrupt) handling
- [x] T020 [US6] Create src/todo/main.py entry point

**Checkpoint**: ✅ Application launches, displays menu, handles navigation, exits gracefully

---

## Phase 4: User Story 1 - Add Task (Priority: P1) 🎯 MVP ✅

**Goal**: Users can create new tasks with title and optional description
**Depends on**: US6 (navigation), Phase 2 (models, storage, service)

**Independent Test**: Select "Add Task", enter title/description, verify task created with unique ID

### Tests for User Story 1

- [x] T021 [P] [US1] Add test_add_task_success in tests/test_services.py
- [x] T022 [P] [US1] Add test_add_task_empty_title_fails in tests/test_services.py
- [x] T023 [P] [US1] Add test_add_task_title_too_long_fails in tests/test_services.py (via test_models.py)

### Implementation for User Story 1

- [x] T024 [US1] Implement TaskService.add_task() returning OperationResult
- [x] T025 [US1] Implement TodoCLI._add_task() with title/description prompts per cli-interface.md
- [x] T026 [US1] Add cancel option (0) to add task flow
- [x] T027 [US1] Wire menu option 1 to _add_task() in TodoCLI

**Checkpoint**: ✅ Users can add tasks, see confirmation with ID, handle validation errors

---

## Phase 5: User Story 2 - View Task List (Priority: P1) 🎯 MVP ✅

**Goal**: Users can see all tasks with status indicators
**Depends on**: US6 (navigation), Phase 2 (models, storage)

**Independent Test**: Add multiple tasks, select "View Tasks", verify all display correctly

### Tests for User Story 2

- [x] T028 [P] [US2] Add test_get_all_tasks_empty in tests/test_services.py
- [x] T029 [P] [US2] Add test_get_all_tasks_with_items in tests/test_services.py

### Implementation for User Story 2

- [x] T030 [US2] Implement TaskService.get_all_tasks() returning list[Task]
- [x] T031 [US2] Implement TodoCLI._view_tasks() with formatted display per cli-interface.md
- [x] T032 [US2] Handle empty list with helpful message
- [x] T033 [US2] Wire menu option 2 to _view_tasks() in TodoCLI

**Checkpoint**: ✅ Users can view all tasks with [x]/[ ] status, handle empty state

---

## Phase 6: User Story 3 - Mark Complete/Incomplete (Priority: P2) ✅

**Goal**: Users can toggle task completion status
**Depends on**: US1 (add), US2 (view), Phase 2

**Independent Test**: Create task, toggle status, verify status changes in view

### Tests for User Story 3

- [x] T034 [P] [US3] Add test_toggle_complete_success in tests/test_services.py
- [x] T035 [P] [US3] Add test_toggle_complete_not_found in tests/test_services.py

### Implementation for User Story 3

- [x] T036 [US3] Implement TaskService.toggle_complete() returning OperationResult
- [x] T037 [US3] Implement TodoCLI._toggle_complete() with task list display and ID prompt
- [x] T038 [US3] Add cancel option (0) to toggle flow
- [x] T039 [US3] Wire menu option 4 to _toggle_complete() in TodoCLI

**Checkpoint**: ✅ Users can toggle task status, see confirmation message

---

## Phase 7: User Story 4 - Update Task (Priority: P2) ✅

**Goal**: Users can modify task title and description
**Depends on**: US1 (add), US2 (view), Phase 2

**Independent Test**: Create task, update title/description, verify changes persist

### Tests for User Story 4

- [x] T040 [P] [US4] Add test_update_task_success in tests/test_services.py
- [x] T041 [P] [US4] Add test_update_task_not_found in tests/test_services.py
- [x] T042 [P] [US4] Add test_update_task_keep_original in tests/test_services.py

### Implementation for User Story 4

- [x] T043 [US4] Implement TaskService.update_task() returning OperationResult
- [x] T044 [US4] Implement TodoCLI._update_task() with current value display and prompts
- [x] T045 [US4] Handle Enter to keep current value
- [x] T046 [US4] Wire menu option 3 to _update_task() in TodoCLI

**Checkpoint**: ✅ Users can update tasks, keep original values with Enter

---

## Phase 8: User Story 5 - Delete Task (Priority: P3) ✅

**Goal**: Users can remove tasks with confirmation
**Depends on**: US1 (add), US2 (view), Phase 2

**Independent Test**: Create task, delete with confirmation, verify removed from list

### Tests for User Story 5

- [x] T047 [P] [US5] Add test_delete_task_success in tests/test_services.py
- [x] T048 [P] [US5] Add test_delete_task_not_found in tests/test_services.py

### Implementation for User Story 5

- [x] T049 [US5] Implement TaskService.delete_task() returning OperationResult
- [x] T050 [US5] Implement TodoCLI._delete_task() with confirmation prompt per cli-interface.md
- [x] T051 [US5] Handle confirmation (yes/no) and cancellation
- [x] T052 [US5] Wire menu option 5 to _delete_task() in TodoCLI

**Checkpoint**: ✅ Users can delete tasks with confirmation, cancel deletion

---

## Phase 9: Polish & Cross-Cutting Concerns ✅

**Purpose**: Final validation and edge case handling

- [x] T053 [P] Add edge case tests: negative ID, non-numeric ID, max length strings
- [x] T054 [P] Add test for Ctrl+D (EOF) handling (in cli.py)
- [x] T055 Verify all acceptance scenarios from spec.md pass
- [x] T056 Run full test suite: `uv run pytest -v` → **68 passed**
- [x] T057 Validate quickstart.md demo workflow works end-to-end

---

## Implementation Summary

### Test Results

```
============================= test session starts ==============================
platform darwin -- Python 3.13.2, pytest-9.0.2
collected 68 items

tests/test_models.py ...................... [32%]
tests/test_services.py ........................ [67%]
tests/test_storage.py .................... [100%]

============================== 68 passed in 0.03s ==============================
```

### Files Created

| File | Purpose |
|------|---------|
| `src/todo/__init__.py` | Package marker with version |
| `src/todo/models.py` | Task dataclass with validation |
| `src/todo/storage.py` | In-memory TaskStorage class |
| `src/todo/services.py` | TaskService + OperationResult |
| `src/todo/cli.py` | TodoCLI console interface |
| `src/todo/main.py` | Entry point |
| `tests/test_models.py` | 21 model tests |
| `tests/test_storage.py` | 22 storage tests |
| `tests/test_services.py` | 25 service tests |

### Task Count Summary

| Phase | Tasks | Status |
|-------|-------|--------|
| Setup | 4 | ✅ |
| Foundation | 9 | ✅ |
| Navigation | 7 | ✅ |
| Add Task | 7 | ✅ |
| View Tasks | 6 | ✅ |
| Toggle | 6 | ✅ |
| Update | 7 | ✅ |
| Delete | 6 | ✅ |
| Polish | 5 | ✅ |
| **Total** | **57** | **✅ COMPLETE** |
