"""Tests for Task model."""

import pytest
from datetime import datetime
from todo.models import Task


class TestTaskCreation:
    """Test Task creation and validation."""

    def test_create_task_with_title_only(self):
        """Task can be created with just a title."""
        task = Task(id=1, title="Buy groceries")
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description is None
        assert task.completed is False
        assert isinstance(task.created_at, datetime)

    def test_create_task_with_description(self):
        """Task can be created with title and description."""
        task = Task(id=1, title="Buy groceries", description="Milk, eggs, bread")
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"

    def test_create_task_empty_title_raises_error(self):
        """Empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Task(id=1, title="")

    def test_create_task_whitespace_title_raises_error(self):
        """Whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Task(id=1, title="   ")

    def test_create_task_title_exceeds_max_length(self):
        """Title exceeding 200 characters raises ValueError."""
        long_title = "a" * 201
        with pytest.raises(ValueError, match="Title cannot exceed 200 characters"):
            Task(id=1, title=long_title)

    def test_create_task_description_exceeds_max_length(self):
        """Description exceeding 1000 characters raises ValueError."""
        long_desc = "a" * 1001
        with pytest.raises(ValueError, match="Description cannot exceed 1000 characters"):
            Task(id=1, title="Test", description=long_desc)


class TestTaskCompletion:
    """Test Task completion toggling."""

    def test_mark_complete(self):
        """Task can be marked complete."""
        task = Task(id=1, title="Test task")
        assert task.completed is False
        task.mark_complete()
        assert task.completed is True

    def test_mark_incomplete(self):
        """Task can be marked incomplete."""
        task = Task(id=1, title="Test task", completed=True)
        task.mark_incomplete()
        assert task.completed is False

    def test_toggle_complete_from_incomplete(self):
        """Toggle changes incomplete to complete."""
        task = Task(id=1, title="Test task")
        task.toggle_complete()
        assert task.completed is True

    def test_toggle_complete_from_complete(self):
        """Toggle changes complete to incomplete."""
        task = Task(id=1, title="Test task", completed=True)
        task.toggle_complete()
        assert task.completed is False

    def test_toggle_updates_timestamp(self):
        """Toggling completion updates updated_at."""
        task = Task(id=1, title="Test task")
        original_updated = task.updated_at
        task.toggle_complete()
        assert task.updated_at >= original_updated


class TestTaskUpdate:
    """Test Task update operations."""

    def test_update_title(self):
        """Task title can be updated."""
        task = Task(id=1, title="Original")
        task.update(title="Updated")
        assert task.title == "Updated"

    def test_update_description(self):
        """Task description can be updated."""
        task = Task(id=1, title="Test", description="Original")
        task.update(description="Updated")
        assert task.description == "Updated"

    def test_update_empty_title_keeps_original(self):
        """Empty title update keeps original title."""
        task = Task(id=1, title="Original")
        task.update(title="")
        assert task.title == "Original"

    def test_update_none_title_keeps_original(self):
        """None title update keeps original title."""
        task = Task(id=1, title="Original")
        task.update(title=None)
        assert task.title == "Original"

    def test_update_empty_description_clears_it(self):
        """Empty description update clears the description."""
        task = Task(id=1, title="Test", description="Original")
        task.update(description="")
        assert task.description is None

    def test_update_updates_timestamp(self):
        """Update changes updated_at timestamp."""
        task = Task(id=1, title="Test")
        original_updated = task.updated_at
        task.update(title="New Title")
        assert task.updated_at >= original_updated


class TestTaskDisplay:
    """Test Task display methods."""

    def test_status_display_incomplete(self):
        """Incomplete task shows [ ]."""
        task = Task(id=1, title="Test")
        assert task.status_display == "[ ]"

    def test_status_display_complete(self):
        """Complete task shows [x]."""
        task = Task(id=1, title="Test", completed=True)
        assert task.status_display == "[x]"

    def test_str_representation(self):
        """String representation includes status, id, and title."""
        task = Task(id=1, title="Buy groceries")
        assert str(task) == "[ ] 1. Buy groceries"

    def test_str_representation_completed(self):
        """Completed task string shows [x]."""
        task = Task(id=1, title="Buy groceries", completed=True)
        assert str(task) == "[x] 1. Buy groceries"
