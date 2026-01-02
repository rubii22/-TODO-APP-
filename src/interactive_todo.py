"""Interactive Todo CLI application with menu interface."""

import sys
from src.services.task_service import TaskService


class InteractiveTodoCLI:
    """Interactive command-line interface for the Todo application."""

    def __init__(self):
        """Initialize the interactive CLI with a task service."""
        self.task_service = TaskService()

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*50)
        print("           WELCOME TO TODO APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
        print("="*50)

    def get_user_choice(self):
        """Get and validate user's menu choice."""
        try:
            choice = input("Enter your choice (1-7): ").strip()
            return int(choice)
        except ValueError:
            print("Invalid input! Please enter a number between 1 and 7.")
            return None

    def handle_add_task(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        if not title:
            print("Error: Title is required!")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if not description:
            description = None

        try:
            task = self.task_service.add_task(title, description)
            print(f"\nTask added successfully!")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            print(f"Description: {task.description if task.description else 'None'}")
            print(f"Status: {'Complete' if task.completed else 'Incomplete'}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_tasks(self):
        """Handle viewing all tasks."""
        print("\n--- View All Tasks ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<3} | {'Status':<8} | {'Title':<20} | {'Description'}")
        print("-" * 60)

        for task in tasks:
            status = "[✓]" if task.completed else "[ ]"
            title = task.title[:18] + ".." if len(task.title) > 18 else task.title
            description = task.description[:20] + ".." if task.description and len(task.description) > 20 else (task.description or "")
            print(f"{task.id:<3} | {status:<8} | {title:<20} | {description}")

    def handle_update_task(self):
        """Handle updating a task."""
        print("\n--- Update Task ---")
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Error: Please enter a valid task ID (number).")
            return

        # Check if task exists
        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found!")
            return

        print(f"Current task: {task.title}")
        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
        if not new_title:
            new_title = task.title

        if not new_title:
            print("Error: Title cannot be empty!")
            return

        new_description = input(f"Enter new description (current: '{task.description or 'None'}', press Enter to keep current): ").strip()
        if new_description == "":
            new_description = task.description

        try:
            updated_task = self.task_service.update_task(task_id, new_title, new_description)
            if updated_task:
                print("\nTask updated successfully!")
                print(f"ID: {updated_task.id}")
                print(f"Title: {updated_task.title}")
                print(f"Description: {updated_task.description if updated_task.description else 'None'}")
                print(f"Status: {'Complete' if updated_task.completed else 'Incomplete'} (unchanged)")
            else:
                print(f"Error: Task with ID {task_id} not found!")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Error: Please enter a valid task ID (number).")
            return

        # Check if task exists before deletion
        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found!")
            return

        print(f"Task to delete: {task.title}")
        confirm = input("Are you sure you want to delete this task? (y/N): ").strip().lower()

        if confirm in ['y', 'yes']:
            success = self.task_service.delete_task(task_id)
            if success:
                print(f"Task with ID {task_id} deleted successfully!")
            else:
                print(f"Error: Task with ID {task_id} not found!")
        else:
            print("Deletion cancelled.")

    def handle_mark_complete(self):
        """Handle marking a task as complete."""
        print("\n--- Mark Task Complete ---")
        try:
            task_id = int(input("Enter task ID to mark complete: "))
        except ValueError:
            print("Error: Please enter a valid task ID (number).")
            return

        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found!")
            return

        success = self.task_service.mark_complete(task_id)
        if success:
            print(f"Task '{task.title}' marked as complete!")
        else:
            print(f"Error: Task with ID {task_id} not found!")

    def handle_mark_incomplete(self):
        """Handle marking a task as incomplete."""
        print("\n--- Mark Task Incomplete ---")
        try:
            task_id = int(input("Enter task ID to mark incomplete: "))
        except ValueError:
            print("Error: Please enter a valid task ID (number).")
            return

        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found!")
            return

        success = self.task_service.mark_incomplete(task_id)
        if success:
            print(f"Task '{task.title}' marked as incomplete!")
        else:
            print(f"Error: Task with ID {task_id} not found!")

    def run(self):
        """Run the interactive CLI application."""
        print("Starting Todo Application...")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.handle_add_task()
            elif choice == 2:
                self.handle_view_tasks()
            elif choice == 3:
                self.handle_update_task()
            elif choice == 4:
                self.handle_delete_task()
            elif choice == 5:
                self.handle_mark_complete()
            elif choice == 6:
                self.handle_mark_incomplete()
            elif choice == 7:
                print("\nThank you for using Todo Application. Goodbye!")
                sys.exit(0)
            else:
                if choice is not None:  # Only show error if input was a number but out of range
                    print("Invalid choice! Please enter a number between 1 and 7.")

            # Pause to let user see the result before showing menu again
            input("\nPress Enter to continue...")


def main():
    """Main function to run the interactive Todo CLI application."""
    cli = InteractiveTodoCLI()
    cli.run()


if __name__ == "__main__":
    main()