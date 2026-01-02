"""Main entry point for the Todo CLI application."""

import argparse
import sys
import os

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.cli.cli import TodoCLI
from src.interactive_todo import InteractiveTodoCLI


def run_interactive():
    """Run the interactive menu-based application."""
    cli = InteractiveTodoCLI()
    cli.run()


def run_command_line():
    """Run the command-line argument-based application."""
    from src.cli.cli import TodoCLI

    cli = TodoCLI()

    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Todo In-Memory Python Console Application",
        prog="todo"
    )

    # Add subparsers for different commands
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task title")
    add_parser.add_argument("description", nargs="?", default=None, help="Task description (optional)")

    # View command
    view_parser = subparsers.add_parser("view", help="View all tasks")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("id", type=int, help="Task ID")
    update_parser.add_argument("new_title", help="New task title")
    update_parser.add_argument("new_description", nargs="?", default=None, help="New task description (optional)")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("id", type=int, help="Task ID")

    # Incomplete command
    incomplete_parser = subparsers.add_parser("incomplete", help="Mark a task as incomplete")
    incomplete_parser.add_argument("id", type=int, help="Task ID")

    # Parse the arguments
    args = parser.parse_args()

    # If no command is provided, show help
    if args.command is None:
        parser.print_help()
        sys.exit(1)

    # Execute the appropriate command
    try:
        if args.command == "add":
            cli.handle_add(args.title, args.description)
        elif args.command == "view":
            cli.handle_view()
        elif args.command == "update":
            cli.handle_update(args.id, args.new_title, args.new_description)
        elif args.command == "delete":
            cli.handle_delete(args.id)
        elif args.command == "complete":
            cli.handle_complete(args.id)
        elif args.command == "incomplete":
            cli.handle_incomplete(args.id)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main function to run the Todo CLI application."""
    import sys

    # Check if any command-line arguments were provided
    if len(sys.argv) == 1:
        # No arguments provided, run interactive mode
        run_interactive()
    else:
        # Arguments provided, run command-line mode
        run_command_line()


if __name__ == "__main__":
    main()