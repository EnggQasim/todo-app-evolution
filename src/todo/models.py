"""Task model for the Todo application."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Represents a todo task.

    Attributes:
        id: Unique identifier (auto-generated)
        title: Task name (1-200 characters, required)
        description: Additional details (0-1000 characters, optional)
        completed: Completion status (default: False)
        created_at: Creation timestamp (auto-generated)
        updated_at: Last modification timestamp (auto-updated)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate task attributes after initialization."""
        self._validate_title(self.title)
        if self.description is not None:
            self._validate_description(self.description)

    @staticmethod
    def _validate_title(title: str) -> None:
        """Validate task title."""
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")
        if len(title) > 200:
            raise ValueError("Title cannot exceed 200 characters")

    @staticmethod
    def _validate_description(description: str) -> None:
        """Validate task description."""
        if len(description) > 1000:
            raise ValueError("Description cannot exceed 1000 characters")

    def mark_complete(self) -> None:
        """Mark task as complete."""
        self.completed = True
        self.updated_at = datetime.now()

    def mark_incomplete(self) -> None:
        """Mark task as incomplete."""
        self.completed = False
        self.updated_at = datetime.now()

    def toggle_complete(self) -> None:
        """Toggle task completion status."""
        self.completed = not self.completed
        self.updated_at = datetime.now()

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """Update task attributes.

        Args:
            title: New title (if provided and not empty)
            description: New description (if provided)
        """
        if title is not None and title.strip():
            self._validate_title(title)
            self.title = title.strip()
        if description is not None:
            if description.strip():
                self._validate_description(description)
                self.description = description.strip()
            else:
                self.description = None
        self.updated_at = datetime.now()

    @property
    def status_display(self) -> str:
        """Return status indicator for display."""
        return "[x]" if self.completed else "[ ]"

    def __str__(self) -> str:
        """String representation for display."""
        return f"{self.status_display} {self.id}. {self.title}"
