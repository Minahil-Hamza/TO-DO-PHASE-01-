"""Main entry point for Todo App - Basic Level."""

from src.todo_manager import TodoManager
from src.ui import ConsoleUI


def main() -> None:
    """Initialize and run the Todo App."""
    # Initialize business logic
    manager = TodoManager()

    # Initialize UI
    ui = ConsoleUI(manager)

    # Run application
    ui.run()


if __name__ == "__main__":
    main()
