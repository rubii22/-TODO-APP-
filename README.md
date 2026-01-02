# Todo In-Memory Python Console Application

A simple interactive todo list application that stores all tasks in memory only, with both command-line and menu-driven interfaces.

## Features

- Interactive menu-driven interface with welcome screen
- Add tasks with titles and optional descriptions
- View all tasks with status indicators
- Update task titles and descriptions
- Delete tasks
- Mark tasks as complete/incomplete
- Command-line interface for direct commands

## Installation

1. Ensure you have Python 3.13+ installed
2. Clone this repository
3. Install dependencies with `uv sync` (if uv is available) or run directly with Python

## Usage

The application stores all data in memory only and does not persist between program runs.

### Interactive Mode (Recommended)
```bash
python src/main.py
```
This starts the interactive menu-driven interface with options:
- 1. Add Task
- 2. View Tasks
- 3. Update Task
- 4. Delete Task
- 5. Mark Task Complete
- 6. Mark Task Incomplete
- 7. Exit

### Command-Line Mode
```bash
python src/main.py add "Task title" ["Optional description"]
python src/main.py view
python src/main.py update <task_id> "New title" ["Optional new description"]
python src/main.py delete <task_id>
python src/main.py complete <task_id>
python src/main.py incomplete <task_id>
```

## Design Notes

- All data is stored in-memory only and is lost when the program exits
- Interactive mode provides a user-friendly menu-driven experience
- Command-line mode allows for direct command execution
- Task IDs are sequential integers starting from 1 for each program run
- Built with a layered architecture: CLI → Services → Models