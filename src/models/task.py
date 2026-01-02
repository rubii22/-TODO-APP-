"""Task model representing a single todo item."""

from typing import Optional
from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo item with ID, title, description, and completion status."""

    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title:
            raise ValueError("Title is required and cannot be empty")

        if len(self.title) > 255:
            raise ValueError("Title must be 255 characters or less")

        if self.description and len(self.description) > 1000:
            raise ValueError("Description must be 1000 characters or less")