"""Tests for TaskService."""

import pytest
from todo.services import TaskService, OperationResult
from todo.storage import TaskStorage


class TestTaskServiceAdd:
    """Test TaskService add task operations."""

    def test_add_task_success(self):
        """Successfully add a task."""
        service = TaskService()
        result = service.add_task("Buy groceries")
        assert result.success is True
        assert "created" in result.message.lower()
        assert result.task is not None
        assert result.task.title == "Buy groceries"

    def test_add_task_with_description(self):
        """Add task with description."""
        service = TaskService()
        result = service.add_task("Buy groceries", "Milk, eggs, bread")
        assert result.success is True
        assert result.task.description == "Milk, eggs, bread"

    def test_add_task_empty_title_fails(self):
        """Adding task with empty title fails."""
        service = TaskService()
        result = service.add_task("")
        assert result.success is False
        assert "empty" in result.message.lower()

    def test_add_task_whitespace_title_fails(self):
        """Adding task with whitespace-only title fails."""
        service = TaskService()
        result = service.add_task("   ")
        assert result.success is False

    def test_add_task_returns_task_id_in_message(self):
        """Success message includes task ID."""
        service = TaskService()
        result = service.add_task("Test task")
        assert "ID" in result.message
        assert str(result.task.id) in result.message


class TestTaskServiceGetAll:
    """Test TaskService get all tasks."""

    def test_get_all_empty(self):
        """Get all returns empty list when no tasks."""
        service = TaskService()
        tasks = service.get_all_tasks()
        assert tasks == []

    def test_get_all_returns_tasks(self):
        """Get all returns all added tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        tasks = service.get_all_tasks()
        assert len(tasks) == 2

    def test_get_all_ordered_by_id(self):
        """Tasks are returned ordered by ID."""
        service = TaskService()
        service.add_task("First")
        service.add_task("Second")
        service.add_task("Third")
        tasks = service.get_all_tasks()
        assert tasks[0].title == "First"
        assert tasks[2].title == "Third"


class TestTaskServiceGetTask:
    """Test TaskService get single task."""

    def test_get_existing_task(self):
        """Get existing task returns the task."""
        service = TaskService()
        result = service.add_task("Test")
        task = service.get_task(result.task.id)
        assert task is not None
        assert task.title == "Test"

    def test_get_nonexistent_task(self):
        """Get non-existent task returns None."""
        service = TaskService()
        task = service.get_task(999)
        assert task is None


class TestTaskServiceUpdate:
    """Test TaskService update task operations."""

    def test_update_task_title(self):
        """Update task title successfully."""
        service = TaskService()
        result = service.add_task("Original")
        update_result = service.update_task(result.task.id, title="Updated")
        assert update_result.success is True
        assert update_result.task.title == "Updated"

    def test_update_task_description(self):
        """Update task description."""
        service = TaskService()
        result = service.add_task("Test", "Original description")
        update_result = service.update_task(result.task.id, description="New description")
        assert update_result.success is True
        assert update_result.task.description == "New description"

    def test_update_nonexistent_task_fails(self):
        """Updating non-existent task fails."""
        service = TaskService()
        result = service.update_task(999, title="Updated")
        assert result.success is False
        assert "not found" in result.message.lower()

    def test_update_preserves_unchanged_fields(self):
        """Update preserves fields not being updated."""
        service = TaskService()
        add_result = service.add_task("Test", "Description")
        service.update_task(add_result.task.id, title="New Title")
        task = service.get_task(add_result.task.id)
        assert task.title == "New Title"
        assert task.description == "Description"


class TestTaskServiceDelete:
    """Test TaskService delete task operations."""

    def test_delete_task_success(self):
        """Successfully delete a task."""
        service = TaskService()
        add_result = service.add_task("To delete")
        delete_result = service.delete_task(add_result.task.id)
        assert delete_result.success is True
        assert "deleted" in delete_result.message.lower()

    def test_delete_nonexistent_task_fails(self):
        """Deleting non-existent task fails."""
        service = TaskService()
        result = service.delete_task(999)
        assert result.success is False
        assert "not found" in result.message.lower()

    def test_deleted_task_not_in_list(self):
        """Deleted task no longer appears in task list."""
        service = TaskService()
        add_result = service.add_task("To delete")
        task_id = add_result.task.id
        service.delete_task(task_id)
        assert service.get_task(task_id) is None
        assert all(t.id != task_id for t in service.get_all_tasks())


class TestTaskServiceToggleComplete:
    """Test TaskService toggle complete operations."""

    def test_toggle_incomplete_to_complete(self):
        """Toggle marks incomplete task as complete."""
        service = TaskService()
        add_result = service.add_task("Test")
        toggle_result = service.toggle_complete(add_result.task.id)
        assert toggle_result.success is True
        assert toggle_result.task.completed is True
        assert "complete" in toggle_result.message.lower()

    def test_toggle_complete_to_incomplete(self):
        """Toggle marks complete task as incomplete."""
        service = TaskService()
        add_result = service.add_task("Test")
        service.toggle_complete(add_result.task.id)  # Make complete
        toggle_result = service.toggle_complete(add_result.task.id)  # Make incomplete
        assert toggle_result.success is True
        assert toggle_result.task.completed is False
        assert "incomplete" in toggle_result.message.lower()

    def test_toggle_nonexistent_task_fails(self):
        """Toggling non-existent task fails."""
        service = TaskService()
        result = service.toggle_complete(999)
        assert result.success is False
        assert "not found" in result.message.lower()


class TestTaskServiceCount:
    """Test TaskService task count."""

    def test_count_empty(self):
        """Count returns 0 for empty service."""
        service = TaskService()
        assert service.task_count() == 0

    def test_count_with_tasks(self):
        """Count returns correct number."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        assert service.task_count() == 2

    def test_count_after_delete(self):
        """Count updates after deletion."""
        service = TaskService()
        result1 = service.add_task("Task 1")
        service.add_task("Task 2")
        service.delete_task(result1.task.id)
        assert service.task_count() == 1


class TestTaskServiceDependencyInjection:
    """Test TaskService with injected storage."""

    def test_custom_storage(self):
        """Service can use custom storage."""
        storage = TaskStorage()
        storage.add("Pre-existing task")
        service = TaskService(storage=storage)
        assert service.task_count() == 1

    def test_shared_storage(self):
        """Multiple services can share storage."""
        storage = TaskStorage()
        service1 = TaskService(storage=storage)
        service2 = TaskService(storage=storage)
        service1.add_task("From service 1")
        assert service2.task_count() == 1
