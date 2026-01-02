"""Task service for managing todo tasks in memory."""

from typing import Dict, List, Optional
from src.models.task import Task


class TaskService:
    """Service class for managing tasks in-memory."""

    def __init__(self):
        """Initialize the task service with an empty in-memory storage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """Add a new task to the in-memory storage.

        Args:
            title: The task title (required)
            description: The task description (optional)

        Returns:
            The created Task object with a unique ID and incomplete status
        """
        # Validate inputs
        if not title:
            raise ValueError("Title is required and cannot be empty")

        if len(title) > 255:
            raise ValueError("Title must be 255 characters or less")

        if description and len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        # Create task with next available ID
        task_id = self._next_id
        task = Task(id=task_id, title=title, description=description, completed=False)

        # Store the task
        self._tasks[task_id] = task

        # Update next ID
        self._next_id += 1

        return task

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks from in-memory storage.

        Returns:
            A list of all tasks, sorted by ID
        """
        return sorted(self._tasks.values(), key=lambda x: x.id)

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, new_title: str, new_description: Optional[str] = None) -> Optional[Task]:
        """Update a task's title and/or description while preserving completion status.

        Args:
            task_id: The ID of the task to update
            new_title: The new title for the task
            new_description: The new description for the task (optional)

        Returns:
            The updated Task object if successful, None if task doesn't exist
        """
        # Validate inputs
        if not new_title:
            raise ValueError("Title cannot be empty")

        if len(new_title) > 255:
            raise ValueError("Title must be 255 characters or less")

        if new_description and len(new_description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        # Check if task exists
        task = self.get_task(task_id)
        if not task:
            return None

        # Update task preserving completion status
        task.title = new_title
        task.description = new_description

        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task from in-memory storage.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if it didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            True if the task was marked complete, False if it didn't exist
        """
        task = self.get_task(task_id)
        if task:
            task.completed = True
            return True
        return False

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete

        Returns:
            True if the task was marked incomplete, False if it didn't exist
        """
        task = self.get_task(task_id)
        if task:
            task.completed = False
            return True
        return False