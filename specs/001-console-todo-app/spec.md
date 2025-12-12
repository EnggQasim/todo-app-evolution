# Feature Specification: In-Memory Console Todo App

**Feature Branch**: `001-console-todo-app`
**Created**: 2025-12-12
**Status**: Draft
**Phase**: I (Hackathon II - Evolution of Todo)
**Input**: User description: "Phase I: In-Memory Console Todo App with 5 basic features - Add Task, View Tasks, Update Task, Mark Complete, Delete Task. Python 3.13+ with UV package manager and pytest for testing."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add Task (Priority: P1)

As a user, I want to add a new task with a title and optional description so that I can track things I need to do.

**Why this priority**: Core functionality - without adding tasks, the application has no purpose. This is the foundational feature that enables all other operations.

**Independent Test**: Can be fully tested by launching the app, selecting "Add Task", entering task details, and verifying the task appears in the list with a unique ID.

**Acceptance Scenarios**:

1. **Given** I am at the main menu, **When** I select "Add Task" and enter "Buy groceries", **Then** a new task is created with title "Buy groceries", a unique auto-generated ID, and completion status set to incomplete.

2. **Given** I am adding a task, **When** I enter title "Buy groceries" and description "Milk, eggs, bread", **Then** both title and description are saved with the task.

3. **Given** I am adding a task, **When** I submit an empty title, **Then** the system displays an error "Title cannot be empty" and prompts for input again.

4. **Given** I have just added a task, **When** the creation succeeds, **Then** the system displays a confirmation message including the task ID.

---

### User Story 2 - View Task List (Priority: P1)

As a user, I want to see all my tasks with their status so that I know what needs to be done.

**Why this priority**: Essential for users to see and manage their tasks. Without viewing capability, users cannot interact with their data.

**Independent Test**: Can be tested by adding multiple tasks and selecting "View Tasks" to verify all tasks display correctly with proper formatting.

**Acceptance Scenarios**:

1. **Given** I have 3 tasks in my list, **When** I select "View Tasks", **Then** all 3 tasks are displayed showing ID, title, completion status indicator, and creation date.

2. **Given** I have no tasks, **When** I select "View Tasks", **Then** the system displays a helpful message "No tasks found. Add a task to get started!"

3. **Given** I have tasks with mixed completion status, **When** I view the list, **Then** completed tasks show `[x]` indicator and incomplete tasks show `[ ]` indicator.

4. **Given** I have a task with description, **When** I view the list, **Then** the description is displayed below the task title.

---

### User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

As a user, I want to mark tasks as complete or incomplete so that I can track my progress.

**Why this priority**: Important for task lifecycle management. Depends on having tasks created first.

**Independent Test**: Can be tested by creating a task, toggling its completion status, and verifying the status changes correctly in the task list.

**Acceptance Scenarios**:

1. **Given** I have an incomplete task with ID 1, **When** I select "Mark Complete" and enter ID 1, **Then** the task completion status changes to complete and displays `[x]`.

2. **Given** I have a complete task with ID 1, **When** I select "Mark Complete" and enter ID 1, **Then** the task completion status toggles back to incomplete and displays `[ ]`.

3. **Given** I enter task ID 999 which does not exist, **When** I try to mark it complete, **Then** the system displays "Task with ID 999 not found".

4. **Given** I successfully toggle a task, **When** the operation completes, **Then** the system confirms "Task 'title' marked as complete" or "marked as incomplete".

---

### User Story 4 - Update Task (Priority: P2)

As a user, I want to update task details so that I can correct mistakes or add more information.

**Why this priority**: Useful for task management but not critical for basic functionality.

**Independent Test**: Can be tested by creating a task, updating its title or description, and verifying the changes persist.

**Acceptance Scenarios**:

1. **Given** I have a task with ID 1 and title "Buy groceries", **When** I select "Update Task", enter ID 1, and provide new title "Buy groceries and fruits", **Then** the task title is updated.

2. **Given** I am updating a task, **When** I press Enter without typing a new title, **Then** the original title is preserved.

3. **Given** I am updating a task, **When** I provide a new description, **Then** the description is updated while the title remains unchanged.

4. **Given** I enter task ID 999 which does not exist, **When** I try to update it, **Then** the system displays "Task with ID 999 not found".

---

### User Story 5 - Delete Task (Priority: P3)

As a user, I want to delete tasks I no longer need so that my list stays organized.

**Why this priority**: Nice to have feature - users can mark tasks complete instead of deleting them.

**Independent Test**: Can be tested by creating a task, deleting it, and verifying it no longer appears in the task list.

**Acceptance Scenarios**:

1. **Given** I have a task with ID 1, **When** I select "Delete Task", enter ID 1, and confirm deletion, **Then** the task is permanently removed from the list.

2. **Given** I deleted task with ID 1, **When** I view the task list, **Then** the deleted task no longer appears.

3. **Given** I enter task ID 999 which does not exist, **When** I try to delete it, **Then** the system displays "Task with ID 999 not found".

4. **Given** I am about to delete a task, **When** prompted for confirmation, **Then** I can cancel the deletion by entering "n" or "no".

---

### User Story 6 - Console Navigation (Priority: P1)

As a user, I want a clear menu-driven interface so that I can easily navigate the application.

**Why this priority**: Essential for usability - users need to know how to interact with the application.

**Independent Test**: Can be tested by launching the app and navigating through all menu options.

**Acceptance Scenarios**:

1. **Given** I launch the application, **When** it starts, **Then** I see a welcome message and main menu with numbered options.

2. **Given** I am at the main menu, **When** I enter an invalid option like "7" or "abc", **Then** the system displays "Invalid option. Please try again." and shows the menu again.

3. **Given** I have completed any operation, **When** the operation finishes, **Then** I am returned to the main menu.

4. **Given** I select "Exit", **When** confirmed, **Then** the application displays "Goodbye!" and terminates gracefully.

5. **Given** I press Ctrl+C at any point, **When** the interrupt is detected, **Then** the application handles it gracefully and exits without error.

---

### Edge Cases

- What happens when task ID is negative? → Display "Invalid task ID. ID must be a positive number."
- What happens when task ID is not a number? → Display "Please enter a valid number."
- What happens when title exceeds 200 characters? → Reject with "Title cannot exceed 200 characters."
- What happens when description exceeds 1000 characters? → Reject with "Description cannot exceed 1000 characters."
- What happens with special characters in title? → Accept and display correctly (Unicode support).
- What happens when user enters empty input at menu? → Re-display the menu prompt.
- What happens on Ctrl+D (EOF)? → Exit gracefully with goodbye message.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a menu-driven console interface with numbered options for all operations.
- **FR-002**: System MUST allow users to create tasks with a title (required, 1-200 characters) and description (optional, 0-1000 characters).
- **FR-003**: System MUST assign a unique auto-incrementing integer ID to each new task.
- **FR-004**: System MUST track completion status (complete/incomplete) for each task, defaulting to incomplete.
- **FR-005**: System MUST track creation timestamp for each task.
- **FR-006**: System MUST track last updated timestamp for each task.
- **FR-007**: System MUST display all tasks with ID, title, completion status indicator, description (if present), and creation date.
- **FR-008**: System MUST allow toggling task completion status by task ID.
- **FR-009**: System MUST allow updating task title and description by task ID.
- **FR-010**: System MUST allow deleting tasks by task ID with confirmation prompt.
- **FR-011**: System MUST validate that task titles are not empty before creation.
- **FR-012**: System MUST provide clear, user-friendly error messages for all invalid operations.
- **FR-013**: System MUST handle keyboard interrupts (Ctrl+C) gracefully.
- **FR-014**: System MUST store all task data in memory (data does not persist between sessions).
- **FR-015**: System MUST return to main menu after each operation completes.

### Key Entities

- **Task**: A todo item representing something the user needs to do
  - id: Unique identifier (positive integer, auto-generated, immutable)
  - title: Short description of the task (string, 1-200 characters, required)
  - description: Detailed information about the task (string, 0-1000 characters, optional)
  - completed: Whether the task is done (boolean, default: false)
  - created_at: When the task was created (timestamp, auto-generated, immutable)
  - updated_at: When the task was last modified (timestamp, auto-updated)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can complete the full task lifecycle (add → view → update → complete → delete) within a single session without errors.
- **SC-002**: All 5 basic operations (Add, View, Update, Complete, Delete) are accessible from the main menu within one selection.
- **SC-003**: 100% of invalid inputs are handled with helpful error messages (no crashes or stack traces shown to users).
- **SC-004**: Users can navigate back to the main menu from any operation by completing or canceling the operation.
- **SC-005**: All acceptance scenarios pass automated testing with pytest.
- **SC-006**: The application starts and displays the menu in under 1 second on standard hardware.

## Assumptions

- Users interact via a standard terminal/command line interface
- Terminal supports basic Unicode characters for status indicators
- Python 3.13+ runtime environment is available
- UV package manager is installed for dependency management
- Data persistence across sessions is NOT required for Phase I (in-memory only)
- Single-user usage only (no concurrent access considerations)
