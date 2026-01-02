# Quickstart Guide: Todo In-Memory Python Console Application

**Feature**: Todo In-Memory Python Console Application
**Date**: 2025-12-31
**Version**: 1.0.0

## Getting Started

This guide will help you get up and running with the Todo In-Memory Python Console Application quickly.

### Prerequisites

- Python 3.13+ installed on your system
- Basic command-line knowledge

### Installation

1. Clone or download the repository
2. Navigate to the project directory
3. Ensure you have Python 3.13+ available:
   ```bash
   python --version
   ```

### Running the Application

The application can be run directly with Python:

```bash
python src/main.py --help
```

This will show you all available commands and their usage.

### Basic Usage Examples

#### Adding Tasks

Add a simple task:
```bash
python src/main.py add "Buy groceries"
```

Add a task with a description:
```bash
python src/main.py add "Walk the dog" "Remember to bring the leash"
```

#### Viewing Tasks

View all tasks:
```bash
python src/main.py view
```

#### Updating Tasks

Update a task's title:
```bash
python src/main.py update 1 "Updated task title"
```

Update a task's title and description:
```bash
python src/main.py update 1 "New title" "New description"
```

#### Deleting Tasks

Delete a task:
```bash
python src/main.py delete 1
```

#### Marking Tasks Complete/Incomplete

Mark a task as complete:
```bash
python src/main.py complete 1
```

Mark a task as incomplete:
```bash
python src/main.py incomplete 1
```

### Sample Workflow

1. Add some tasks:
   ```bash
   python src/main.py add "Complete project proposal" "Finish writing and submit to manager"
   python src/main.py add "Buy milk"
   python src/main.py add "Call dentist" "Schedule annual checkup"
   ```

2. View your tasks:
   ```bash
   python src/main.py view
   ```

3. Mark a task as complete:
   ```bash
   python src/main.py complete 2
   ```

4. Update a task:
   ```bash
   python src/main.py update 1 "Complete project proposal" "Finish writing, review, and submit to manager"
   ```

5. View your updated task list:
   ```bash
   python src/main.py view
   ```

### Error Handling

The application provides clear error messages for common issues:

- **Invalid task ID**: "Error: Task with ID {id} not found"
- **Missing title**: "Error: Title is required"
- **Unknown command**: "Error: Unknown command. Use 'python todo.py --help' for available commands"

### Important Notes

- All data is stored in memory only and will be lost when the application exits
- Task IDs are sequential integers starting from 1
- The application supports up to 1000 tasks in memory
- All commands provide user-friendly feedback