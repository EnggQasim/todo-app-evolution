# CLI Interface Contract: In-Memory Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2025-12-12
**Source**: [spec.md](../spec.md) User Stories and Acceptance Scenarios

## Overview

This document defines the interface contract for the console-based todo application. It specifies the expected inputs, outputs, and behaviors for all user interactions.

---

## Main Menu

### Display Format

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
Enter choice (1-6):
```

### Input Specification

| Input | Action | Valid Values |
|-------|--------|--------------|
| `1` | Navigate to Add Task | Single character |
| `2` | Navigate to View Tasks | Single character |
| `3` | Navigate to Update Task | Single character |
| `4` | Navigate to Toggle Complete | Single character |
| `5` | Navigate to Delete Task | Single character |
| `6` | Exit application | Single character |
| Other | Display error, re-prompt | Any other input |

### Error Response

```
Invalid choice. Please enter a number between 1 and 6.
```

---

## 1. Add Task

### Flow

```
User selects "1" → Prompt for title → Prompt for description (optional) → Create task → Show confirmation → Return to menu
```

### Prompts

```
=== ADD TASK ===
Enter task title (or 0 to cancel):
Enter description (optional, press Enter to skip):
```

### Success Response

```
✓ Task created successfully!
  ID: {id}
  Title: {title}

Press Enter to continue...
```

### Error Responses

| Condition | Message |
|-----------|---------|
| Empty title | `✗ Error: Title cannot be empty` |
| Title > 200 chars | `✗ Error: Title cannot exceed 200 characters` |
| Description > 1000 chars | `✗ Error: Description cannot exceed 1000 characters` |
| User cancels (enters 0) | `Cancelled. Returning to menu...` |

---

## 2. View Tasks

### Flow

```
User selects "2" → Display all tasks → Return to menu
```

### Display Format (with tasks)

```
=== TASK LIST ===
Total: {count} task(s)

[ ] 1. Buy groceries
[x] 2. Complete homework
[ ] 3. Call mom

Press Enter to continue...
```

### Display Format (empty)

```
=== TASK LIST ===
No tasks yet. Add your first task!

Press Enter to continue...
```

### Status Indicators

| Status | Display |
|--------|---------|
| Incomplete | `[ ]` |
| Complete | `[x]` |

---

## 3. Update Task

### Flow

```
User selects "3" → Show task list → Prompt for task ID → Prompt for new title → Prompt for new description → Update task → Show confirmation → Return to menu
```

### Prompts

```
=== UPDATE TASK ===
Current tasks:
[ ] 1. Buy groceries
[x] 2. Complete homework

Enter task ID to update (or 0 to cancel):
Current title: Buy groceries
Enter new title (or press Enter to keep current):
Current description: Get milk, eggs, bread
Enter new description (or press Enter to keep current):
```

### Success Response

```
✓ Task updated successfully!
  ID: {id}
  Title: {new_title}

Press Enter to continue...
```

### Error Responses

| Condition | Message |
|-----------|---------|
| Invalid ID format | `✗ Error: Please enter a valid number` |
| Task not found | `✗ Error: Task with ID {id} not found` |
| No tasks exist | `No tasks to update. Add some tasks first!` |
| Empty title provided | `✗ Error: Title cannot be empty` |
| User cancels (enters 0) | `Cancelled. Returning to menu...` |

---

## 4. Mark Complete/Incomplete

### Flow

```
User selects "4" → Show task list → Prompt for task ID → Toggle status → Show confirmation → Return to menu
```

### Prompts

```
=== MARK COMPLETE/INCOMPLETE ===
Current tasks:
[ ] 1. Buy groceries
[x] 2. Complete homework

Enter task ID to toggle (or 0 to cancel):
```

### Success Response (marked complete)

```
✓ Task marked as complete!
  [x] 1. Buy groceries

Press Enter to continue...
```

### Success Response (marked incomplete)

```
✓ Task marked as incomplete!
  [ ] 2. Complete homework

Press Enter to continue...
```

### Error Responses

| Condition | Message |
|-----------|---------|
| Invalid ID format | `✗ Error: Please enter a valid number` |
| Task not found | `✗ Error: Task with ID {id} not found` |
| No tasks exist | `No tasks to mark. Add some tasks first!` |
| User cancels (enters 0) | `Cancelled. Returning to menu...` |

---

## 5. Delete Task

### Flow

```
User selects "5" → Show task list → Prompt for task ID → Confirm deletion → Delete task → Show confirmation → Return to menu
```

### Prompts

```
=== DELETE TASK ===
Current tasks:
[ ] 1. Buy groceries
[x] 2. Complete homework

Enter task ID to delete (or 0 to cancel):
```

### Confirmation Prompt

```
Are you sure you want to delete this task?
  [ ] 1. Buy groceries

Type 'yes' to confirm (or anything else to cancel):
```

### Success Response

```
✓ Task deleted successfully!

Press Enter to continue...
```

### Error Responses

| Condition | Message |
|-----------|---------|
| Invalid ID format | `✗ Error: Please enter a valid number` |
| Task not found | `✗ Error: Task with ID {id} not found` |
| No tasks exist | `No tasks to delete. Add some tasks first!` |
| User cancels (enters 0) | `Cancelled. Returning to menu...` |
| Deletion not confirmed | `Deletion cancelled. Returning to menu...` |

---

## 6. Exit

### Flow

```
User selects "6" → Display goodbye message → Terminate application
```

### Output

```
Thank you for using Todo App. Goodbye!
```

---

## Universal Behaviors

### Input Handling

| Behavior | Description |
|----------|-------------|
| Whitespace trimming | All string inputs are trimmed before processing |
| Case insensitivity | Menu choices are case-insensitive where applicable |
| Empty input | Empty input (just Enter) returns to menu or keeps current value |
| Cancel option | `0` cancels current operation and returns to menu |

### Screen Clear

The screen is NOT cleared between operations to preserve terminal history. Operations are separated by visual dividers.

### Error Display

All errors follow the format:
```
✗ Error: {error_message}
```

### Success Display

All successes follow the format:
```
✓ {success_message}
```

---

## Keyboard Interrupt Handling

| Signal | Behavior |
|--------|----------|
| Ctrl+C | Display `\nGoodbye!` and exit gracefully |
| Ctrl+D (EOF) | Treat as exit command |

---

## Character Encoding

- UTF-8 encoding for all input/output
- Box-drawing characters for menu borders
- Checkmark (✓) and cross (✗) for feedback
- Support for Unicode in task titles and descriptions

---

## Testing Contracts

### Input Scenarios to Test

| Scenario | Input | Expected Output |
|----------|-------|-----------------|
| Valid menu choice | `1` | Navigate to Add Task |
| Invalid menu choice | `7` | Error message, re-prompt |
| Non-numeric menu choice | `abc` | Error message, re-prompt |
| Empty menu choice | `` (Enter) | Error message, re-prompt |
| Add task with valid title | `Buy milk` | Task created confirmation |
| Add task with empty title | `` (Enter) | Title cannot be empty |
| Update non-existent task | `999` | Task not found error |
| Delete with confirmation | `yes` | Task deleted confirmation |
| Delete without confirmation | `no` | Deletion cancelled |

### Edge Cases

| Edge Case | Input | Expected Behavior |
|-----------|-------|-------------------|
| Title at max length (200) | 200-char string | Accept and create |
| Title over max (201) | 201-char string | Reject with error |
| Description at max (1000) | 1000-char string | Accept and create |
| Special characters in title | `Buy milk & eggs` | Accept and create |
| Numeric title | `123` | Accept and create |
