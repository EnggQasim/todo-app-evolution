"""In-memory storage for tasks."""

from typing import Optional
from todo.models import Task


class TaskStorage:
    """In-memory storage for Task objects.

    Provides CRUD operations for tasks with auto-incrementing IDs.
    """

    def __init__(self) -> None:
        """Initialize empty storage."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, title: str, description: Optional[str] = None) -> Task:
        """Create and store a new task.

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            The created Task object

        Raises:
            ValueError: If title is invalid
        """
        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip() if description else None
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by ID.

        Args:
            task_id: The task ID to look up

        Returns:
            The Task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks, ordered by ID
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def update(self, task_id: int, title: Optional[str] = None,
               description: Optional[str] = None) -> Optional[Task]:
        """Update an existing task.

        Args:
            task_id: ID of task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated Task if found, None otherwise
        """
        task = self.get(task_id)
        if task is None:
            return None
        task.update(title, description)
        return task

    def delete(self, task_id: int) -> Optional[Task]:
        """Delete a task by ID.

        Args:
            task_id: ID of task to delete

        Returns:
            The deleted Task if found, None otherwise
        """
        return self._tasks.pop(task_id, None)

    def toggle_complete(self, task_id: int) -> Optional[Task]:
        """Toggle task completion status.

        Args:
            task_id: ID of task to toggle

        Returns:
            The updated Task if found, None otherwise
        """
        task = self.get(task_id)
        if task is None:
            return None
        task.toggle_complete()
        return task

    def count(self) -> int:
        """Return the number of tasks."""
        return len(self._tasks)

    def clear(self) -> None:
        """Remove all tasks."""
        self._tasks.clear()
        self._next_id = 1
