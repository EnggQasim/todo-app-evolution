"""Command-line interface for the Todo application."""

import sys
from typing import Optional
from todo.services import TaskService


class TodoCLI:
    """Console interface for the Todo application.

    Provides a menu-driven interface for task management operations.
    """

    MENU_OPTIONS = """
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
"""

    WELCOME_MESSAGE = """
╔════════════════════════════════════════════════════╗
║     Welcome to Todo App - Phase I Console          ║
║     Manage your tasks efficiently!                 ║
╚════════════════════════════════════════════════════╝
"""

    def __init__(self, service: Optional[TaskService] = None) -> None:
        """Initialize CLI with service layer.

        Args:
            service: TaskService instance (creates new if not provided)
        """
        self._service = service or TaskService()
        self._running = False

    def run(self) -> None:
        """Start the CLI main loop."""
        self._running = True
        print(self.WELCOME_MESSAGE)

        while self._running:
            try:
                self._show_menu()
                choice = self._get_input("Select an option: ")
                self._handle_choice(choice)
            except KeyboardInterrupt:
                print("\n")
                self._exit()
            except EOFError:
                print("\n")
                self._exit()

    def _show_menu(self) -> None:
        """Display the main menu."""
        print(self.MENU_OPTIONS)

    def _get_input(self, prompt: str) -> str:
        """Get input from user with prompt.

        Args:
            prompt: The prompt to display

        Returns:
            User input string
        """
        return input(prompt).strip()

    def _get_task_id(self, prompt: str = "Enter task ID: ") -> Optional[int]:
        """Get and validate a task ID from user.

        Args:
            prompt: The prompt to display

        Returns:
            Valid task ID or None if invalid/cancelled
        """
        try:
            id_str = self._get_input(prompt)
            if id_str.lower() in ('0', 'back', 'cancel'):
                return None
            task_id = int(id_str)
            if task_id < 1:
                print("❌ Invalid task ID. ID must be a positive number.")
                return None
            return task_id
        except ValueError:
            print("❌ Please enter a valid number.")
            return None

    def _handle_choice(self, choice: str) -> None:
        """Handle menu selection.

        Args:
            choice: The user's menu selection
        """
        handlers = {
            '1': self._add_task,
            '2': self._view_tasks,
            '3': self._update_task,
            '4': self._toggle_complete,
            '5': self._delete_task,
            '6': self._exit,
        }

        handler = handlers.get(choice)
        if handler:
            handler()
        else:
            print("❌ Invalid option. Please try again.")

    def _add_task(self) -> None:
        """Handle add task operation."""
        print("\n📝 ADD NEW TASK")
        print("-" * 30)

        title = self._get_input("Enter task title: ")
        if not title:
            print("❌ Title cannot be empty.")
            return

        description = self._get_input("Enter description (optional, press Enter to skip): ")

        result = self._service.add_task(title, description if description else None)

        if result.success:
            print(f"✅ {result.message}")
        else:
            print(f"❌ {result.message}")

    def _view_tasks(self) -> None:
        """Handle view tasks operation."""
        print("\n📋 YOUR TASKS")
        print("-" * 50)

        tasks = self._service.get_all_tasks()

        if not tasks:
            print("No tasks found. Add a task to get started!")
            return

        for task in tasks:
            status = "[x]" if task.completed else "[ ]"
            created = task.created_at.strftime("%Y-%m-%d %H:%M")
            print(f"{status} {task.id}. {task.title}")
            if task.description:
                print(f"      └─ {task.description}")
            print(f"      └─ Created: {created}")

        print("-" * 50)
        completed = sum(1 for t in tasks if t.completed)
        print(f"Total: {len(tasks)} tasks | Completed: {completed} | Pending: {len(tasks) - completed}")

    def _update_task(self) -> None:
        """Handle update task operation."""
        print("\n✏️  UPDATE TASK")
        print("-" * 30)
        print("Enter '0' or 'back' to cancel")

        task_id = self._get_task_id()
        if task_id is None:
            return

        task = self._service.get_task(task_id)
        if task is None:
            print(f"❌ Task with ID {task_id} not found")
            return

        print(f"\nCurrent title: {task.title}")
        new_title = self._get_input("Enter new title (press Enter to keep current): ")

        print(f"Current description: {task.description or '(none)'}")
        new_description = self._get_input("Enter new description (press Enter to keep current): ")

        result = self._service.update_task(
            task_id,
            new_title if new_title else None,
            new_description if new_description else None
        )

        if result.success:
            print(f"✅ {result.message}")
        else:
            print(f"❌ {result.message}")

    def _toggle_complete(self) -> None:
        """Handle toggle complete operation."""
        print("\n✓ MARK COMPLETE/INCOMPLETE")
        print("-" * 30)
        print("Enter '0' or 'back' to cancel")

        task_id = self._get_task_id()
        if task_id is None:
            return

        result = self._service.toggle_complete(task_id)

        if result.success:
            print(f"✅ {result.message}")
        else:
            print(f"❌ {result.message}")

    def _delete_task(self) -> None:
        """Handle delete task operation."""
        print("\n🗑️  DELETE TASK")
        print("-" * 30)
        print("Enter '0' or 'back' to cancel")

        task_id = self._get_task_id()
        if task_id is None:
            return

        # Confirm deletion
        task = self._service.get_task(task_id)
        if task is None:
            print(f"❌ Task with ID {task_id} not found")
            return

        confirm = self._get_input(f"Delete '{task.title}'? (y/n): ")
        if confirm.lower() != 'y':
            print("Deletion cancelled.")
            return

        result = self._service.delete_task(task_id)

        if result.success:
            print(f"✅ {result.message}")
        else:
            print(f"❌ {result.message}")

    def _exit(self) -> None:
        """Handle exit operation."""
        self._running = False
        print("\n👋 Goodbye! Your tasks await you next time.")
        sys.exit(0)
