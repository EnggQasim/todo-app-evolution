"""Business logic for task operations."""

from dataclasses import dataclass
from typing import Optional
from todo.models import Task
from todo.storage import TaskStorage


@dataclass
class OperationResult:
    """Result of a task operation.

    Attributes:
        success: Whether the operation succeeded
        message: Human-readable message about the result
        task: The affected task (if applicable)
    """
    success: bool
    message: str
    task: Optional[Task] = None


class TaskService:
    """Service layer for task operations.

    Handles business logic and provides user-friendly responses.
    """

    def __init__(self, storage: Optional[TaskStorage] = None) -> None:
        """Initialize service with storage.

        Args:
            storage: TaskStorage instance (creates new if not provided)
        """
        self._storage = storage or TaskStorage()

    def add_task(self, title: str, description: Optional[str] = None) -> OperationResult:
        """Add a new task.

        Args:
            title: Task title
            description: Optional task description

        Returns:
            OperationResult with success status and message
        """
        if not title or not title.strip():
            return OperationResult(
                success=False,
                message="Title cannot be empty"
            )

        try:
            task = self._storage.add(title, description)
            return OperationResult(
                success=True,
                message=f"Task '{task.title}' created with ID {task.id}",
                task=task
            )
        except ValueError as e:
            return OperationResult(
                success=False,
                message=str(e)
            )

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks.

        Returns:
            List of all tasks
        """
        return self._storage.get_all()

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID.

        Args:
            task_id: The task ID

        Returns:
            The Task if found, None otherwise
        """
        return self._storage.get(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None) -> OperationResult:
        """Update an existing task.

        Args:
            task_id: ID of task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            OperationResult with success status and message
        """
        task = self._storage.get(task_id)
        if task is None:
            return OperationResult(
                success=False,
                message=f"Task with ID {task_id} not found"
            )

        try:
            updated_task = self._storage.update(task_id, title, description)
            return OperationResult(
                success=True,
                message=f"Task '{updated_task.title}' updated",
                task=updated_task
            )
        except ValueError as e:
            return OperationResult(
                success=False,
                message=str(e)
            )

    def delete_task(self, task_id: int) -> OperationResult:
        """Delete a task.

        Args:
            task_id: ID of task to delete

        Returns:
            OperationResult with success status and message
        """
        task = self._storage.delete(task_id)
        if task is None:
            return OperationResult(
                success=False,
                message=f"Task with ID {task_id} not found"
            )

        return OperationResult(
            success=True,
            message=f"Task '{task.title}' deleted",
            task=task
        )

    def toggle_complete(self, task_id: int) -> OperationResult:
        """Toggle task completion status.

        Args:
            task_id: ID of task to toggle

        Returns:
            OperationResult with success status and message
        """
        task = self._storage.toggle_complete(task_id)
        if task is None:
            return OperationResult(
                success=False,
                message=f"Task with ID {task_id} not found"
            )

        status = "complete" if task.completed else "incomplete"
        return OperationResult(
            success=True,
            message=f"Task '{task.title}' marked as {status}",
            task=task
        )

    def task_count(self) -> int:
        """Get total number of tasks."""
        return self._storage.count()
