"""Data models for Todo App - Basic Level."""

from datetime import datetime
from typing import Optional, TypedDict


class TodoItemDict(TypedDict):
    """Type definition for TodoItem dictionary.

    Represents a single todo task with all required and optional fields.
    """
    id: int                      # Unique identifier (auto-generated, sequential)
    title: str                   # Task title (required, max 200 chars)
    description: str             # Task details (optional, max 1000 chars)
    completed: bool              # Completion status (default: False)
    priority: str                # Priority level: "high", "medium", "low"
    tags: list[str]              # Category labels (optional)
    created_at: datetime         # Creation timestamp (auto-generated)
    updated_at: datetime         # Last modification timestamp (auto-generated)
    due_date: Optional[datetime] # Optional deadline
