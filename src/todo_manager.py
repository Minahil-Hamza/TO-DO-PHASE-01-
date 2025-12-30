"""TodoManager - Business logic for todo operations."""

from datetime import datetime
from typing import Optional
from src.models import TodoItemDict


class TodoManager:
    """Manages the collection of todo items with CRUD operations.

    Maintains an in-memory list of tasks with auto-incrementing IDs.
    Provides methods for adding, viewing, and deleting tasks.
    """

    def __init__(self) -> None:
        """Initialize TodoManager with empty task list."""
        self.tasks: list[dict] = []
        self._next_id: int = 1

    def _validate_title(self, title: str) -> None:
        """Validate task title.

        Args:
            title: Task title to validate

        Raises:
            ValueError: If title is empty or exceeds 200 characters
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty. Please enter a title.")
        if len(title) > 200:
            raise ValueError("Title too long. Maximum 200 characters allowed.")

    def _validate_description(self, description: str) -> None:
        """Validate task description.

        Args:
            description: Task description to validate

        Raises:
            ValueError: If description exceeds 1000 characters
        """
        if len(description) > 1000:
            raise ValueError("Description too long. Maximum 1000 characters allowed.")

    def _validate_priority(self, priority: str) -> str:
        """Validate and normalize priority level.

        Args:
            priority: Priority level to validate

        Returns:
            Normalized priority (lowercase)

        Raises:
            ValueError: If priority not in ["high", "medium", "low"]
        """
        valid_priorities = ["high", "medium", "low"]
        if priority.lower() not in valid_priorities:
            raise ValueError("Invalid priority. Please choose: high, medium, or low.")
        return priority.lower()

    def _parse_tags(self, tags: str) -> list[str]:
        """Parse comma-separated tags string into list.

        Args:
            tags: Comma-separated tags string

        Returns:
            List of normalized tags (lowercase, no duplicates, no empty strings)
        """
        if not tags or not tags.strip():
            return []

        # Split by comma, strip whitespace, convert to lowercase, remove empty
        tag_list = [tag.strip().lower() for tag in tags.split(",") if tag.strip()]

        # Remove duplicates while preserving order
        seen = set()
        unique_tags = []

        for tag in tag_list:
            if tag not in seen:
                seen.add(tag)
                unique_tags.append(tag)

        return unique_tags

    def _parse_due_date(self, due_date: str) -> Optional[datetime]:
        """Parse due date string into datetime object.

        Args:
            due_date: Due date string in format "YYYY-MM-DD HH:MM" or "YYYY-MM-DD"

        Returns:
            datetime object or None if empty

        Raises:
            ValueError: If format is invalid
        """
        if not due_date or not due_date.strip():
            return None

        try:
            # Handle both "YYYY-MM-DD HH:MM" and "YYYY-MM-DD" formats
            if len(due_date.strip()) == 10:  # Just date
                return datetime.fromisoformat(f"{due_date.strip()} 00:00")
            else:
                return datetime.fromisoformat(due_date.strip())
        except ValueError:
            raise ValueError("Invalid date format. Please use: YYYY-MM-DD HH:MM")

    def add_task(
        self,
        title: str,
        description: str = "",
        priority: str = "medium",
        tags: str = "",
        due_date: str = ""
    ) -> dict:
        """Create a new todo task with validation.

        Args:
            title: Task title (required)
            description: Task details (optional, default="")
            priority: Priority level (optional, default="medium")
            tags: Comma-separated tags (optional, default="")
            due_date: Due date in format "YYYY-MM-DD HH:MM" (optional, default="")

        Returns:
            The created TodoItem dictionary with all fields populated

        Raises:
            ValueError: If validation fails for any field
        """
        # Validate inputs
        self._validate_title(title)
        self._validate_description(description)
        validated_priority = self._validate_priority(priority)
        parsed_tags = self._parse_tags(tags)
        parsed_due_date = self._parse_due_date(due_date)

        # Generate timestamps
        now = datetime.now()

        # Create task dictionary
        task: dict = {
            "id": self._next_id,
            "title": title.strip(),
            "description": description,
            "completed": False,
            "priority": validated_priority,
            "tags": parsed_tags,
            "created_at": now,
            "updated_at": now,
            "due_date": parsed_due_date
        }

        # Add to list and increment ID
        self.tasks.append(task)
        self._next_id += 1

        return task

    def view_all_tasks(self) -> list[dict]:
        """Retrieve all tasks in the collection.

        Returns:
            List of all TodoItem dictionaries (may be empty)
        """
        return self.tasks

    def _find_task_by_id(self, task_id: int) -> Optional[dict]:
        """Search for task by ID.

        Args:
            task_id: The ID to search for

        Returns:
            dict (TodoItem) if found, None if not found
        """
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None

    def delete_task(self, task_id: int) -> None:
        """Remove a task from the collection by ID.

        Args:
            task_id: The ID of the task to delete

        Raises:
            ValueError: If task with given ID does not exist
        """
        task = self._find_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task ID {task_id} not found")

        self.tasks.remove(task)
