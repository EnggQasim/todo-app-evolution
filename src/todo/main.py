"""Main entry point for the Todo application."""

from todo.cli import TodoCLI


def main() -> None:
    """Start the Todo CLI application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
