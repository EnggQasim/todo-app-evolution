"""Tests for TaskStorage."""

import pytest
from todo.storage import TaskStorage


class TestTaskStorageAdd:
    """Test TaskStorage add operations."""

    def test_add_task_returns_task(self):
        """Adding a task returns the created Task."""
        storage = TaskStorage()
        task = storage.add("Buy groceries")
        assert task.title == "Buy groceries"
        assert task.id == 1

    def test_add_task_with_description(self):
        """Task can be added with description."""
        storage = TaskStorage()
        task = storage.add("Buy groceries", "Milk, eggs, bread")
        assert task.description == "Milk, eggs, bread"

    def test_add_task_auto_increments_id(self):
        """Each task gets a unique auto-incremented ID."""
        storage = TaskStorage()
        task1 = storage.add("Task 1")
        task2 = storage.add("Task 2")
        task3 = storage.add("Task 3")
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_strips_whitespace(self):
        """Task title is trimmed."""
        storage = TaskStorage()
        task = storage.add("  Buy groceries  ")
        assert task.title == "Buy groceries"

    def test_add_empty_title_raises_error(self):
        """Adding task with empty title raises ValueError."""
        storage = TaskStorage()
        with pytest.raises(ValueError):
            storage.add("")


class TestTaskStorageGet:
    """Test TaskStorage get operations."""

    def test_get_existing_task(self):
        """Get returns the correct task."""
        storage = TaskStorage()
        created = storage.add("Test task")
        retrieved = storage.get(created.id)
        assert retrieved is not None
        assert retrieved.id == created.id
        assert retrieved.title == "Test task"

    def test_get_nonexistent_task(self):
        """Get returns None for non-existent ID."""
        storage = TaskStorage()
        assert storage.get(999) is None

    def test_get_all_empty_storage(self):
        """Get all returns empty list when storage is empty."""
        storage = TaskStorage()
        assert storage.get_all() == []

    def test_get_all_returns_all_tasks(self):
        """Get all returns all stored tasks."""
        storage = TaskStorage()
        storage.add("Task 1")
        storage.add("Task 2")
        storage.add("Task 3")
        tasks = storage.get_all()
        assert len(tasks) == 3

    def test_get_all_ordered_by_id(self):
        """Get all returns tasks ordered by ID."""
        storage = TaskStorage()
        storage.add("Task 1")
        storage.add("Task 2")
        storage.add("Task 3")
        tasks = storage.get_all()
        assert [t.id for t in tasks] == [1, 2, 3]


class TestTaskStorageUpdate:
    """Test TaskStorage update operations."""

    def test_update_existing_task(self):
        """Update modifies existing task."""
        storage = TaskStorage()
        task = storage.add("Original")
        updated = storage.update(task.id, title="Updated")
        assert updated is not None
        assert updated.title == "Updated"

    def test_update_nonexistent_task(self):
        """Update returns None for non-existent task."""
        storage = TaskStorage()
        result = storage.update(999, title="Updated")
        assert result is None

    def test_update_partial(self):
        """Update can modify only some fields."""
        storage = TaskStorage()
        task = storage.add("Original", "Description")
        storage.update(task.id, description="New description")
        assert task.title == "Original"
        assert task.description == "New description"


class TestTaskStorageDelete:
    """Test TaskStorage delete operations."""

    def test_delete_existing_task(self):
        """Delete removes and returns the task."""
        storage = TaskStorage()
        task = storage.add("To delete")
        deleted = storage.delete(task.id)
        assert deleted is not None
        assert deleted.id == task.id
        assert storage.get(task.id) is None

    def test_delete_nonexistent_task(self):
        """Delete returns None for non-existent task."""
        storage = TaskStorage()
        result = storage.delete(999)
        assert result is None

    def test_delete_updates_count(self):
        """Delete decreases task count."""
        storage = TaskStorage()
        storage.add("Task 1")
        storage.add("Task 2")
        assert storage.count() == 2
        storage.delete(1)
        assert storage.count() == 1


class TestTaskStorageToggle:
    """Test TaskStorage toggle complete operations."""

    def test_toggle_complete(self):
        """Toggle changes completion status."""
        storage = TaskStorage()
        task = storage.add("Test")
        assert task.completed is False
        storage.toggle_complete(task.id)
        assert task.completed is True

    def test_toggle_nonexistent_task(self):
        """Toggle returns None for non-existent task."""
        storage = TaskStorage()
        result = storage.toggle_complete(999)
        assert result is None


class TestTaskStorageUtilities:
    """Test TaskStorage utility methods."""

    def test_count_empty(self):
        """Count returns 0 for empty storage."""
        storage = TaskStorage()
        assert storage.count() == 0

    def test_count_with_tasks(self):
        """Count returns correct number of tasks."""
        storage = TaskStorage()
        storage.add("Task 1")
        storage.add("Task 2")
        assert storage.count() == 2

    def test_clear_removes_all_tasks(self):
        """Clear removes all tasks."""
        storage = TaskStorage()
        storage.add("Task 1")
        storage.add("Task 2")
        storage.clear()
        assert storage.count() == 0
        assert storage.get_all() == []

    def test_clear_resets_id_counter(self):
        """Clear resets the ID counter."""
        storage = TaskStorage()
        storage.add("Task 1")
        storage.add("Task 2")
        storage.clear()
        new_task = storage.add("New task")
        assert new_task.id == 1
