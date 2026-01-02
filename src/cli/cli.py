"""CLI interface for the Todo application."""

from typing import Optional
from src.services.task_service import TaskService


class TodoCLI:
    """Command-line interface for the Todo application."""

    def __init__(self):
        """Initialize the CLI with a task service."""
        self.task_service = TaskService()

    def handle_add(self, title: str, description: Optional[str] = None):
        """Handle the add command."""
        try:
            task = self.task_service.add_task(title, description)
            print("Task added successfully!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            print(f"Description: {task.description if task.description else ''}")
            print(f"Status: {'Complete' if task.completed else 'Incomplete'}")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)

    def handle_view(self):
        """Handle the view command."""
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print("--- Task List ---")
        print("ID  | Status | Title                    | Description")
        print("----|--------|--------------------------|-------------------")

        for task in tasks:
            status = "[✓]" if task.completed else "[ ]"
            title = task.title[:24]  # Truncate title if too long
            description = task.description[:19] if task.description else ""  # Truncate description if too long
            print(f"{task.id:<3} | {status}    | {title:<24} | {description}")

    def handle_update(self, task_id: int, new_title: str, new_description: Optional[str] = None):
        """Handle the update command."""
        try:
            task = self.task_service.update_task(task_id, new_title, new_description)
            if task:
                print("Task updated successfully!")
                print(f"ID: {task.id}")
                print(f"Title: {task.title}")
                print(f"Description: {task.description if task.description else ''}")
                print(f"Status: {'Complete' if task.completed else 'Incomplete'} (unchanged)")
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)

    def handle_delete(self, task_id: int):
        """Handle the delete command."""
        success = self.task_service.delete_task(task_id)
        if success:
            print("Task deleted successfully!")
            print(f"ID: {task_id}")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)

    def handle_complete(self, task_id: int):
        """Handle the complete command."""
        success = self.task_service.mark_complete(task_id)
        if success:
            task = self.task_service.get_task(task_id)
            if task:
                print("Task marked as complete!")
                print(f"ID: {task_id}")
                print(f"Title: {task.title}")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)

    def handle_incomplete(self, task_id: int):
        """Handle the incomplete command."""
        success = self.task_service.mark_incomplete(task_id)
        if success:
            task = self.task_service.get_task(task_id)
            if task:
                print("Task marked as incomplete!")
                print(f"ID: {task_id}")
                print(f"Title: {task.title}")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)