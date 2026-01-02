# CLI API Contract: Todo In-Memory Python Console Application

**Feature**: Todo In-Memory Python Console Application
**Date**: 2025-12-31
**Version**: 1.0.0

## Overview

Command-line interface contract for the Todo application with 5 core operations. All commands are accessed through the main entry point with subcommands.

## Command Structure

```
python todo.py <command> [arguments]
```

## Commands

### 1. Add Task
```
python todo.py add <title> [description]
```

**Description**: Adds a new task to the in-memory list

**Parameters**:
- `title` (string, required): The task title
- `description` (string, optional): Additional task details

**Success Response**:
```
Task added successfully!
ID: {id}
Title: {title}
Description: {description}
Status: Incomplete
```

**Error Responses**:
- If title is empty: "Error: Title is required"
- If title exceeds 255 characters: "Error: Title must be 255 characters or less"

### 2. View Tasks
```
python todo.py view
```

**Description**: Displays all tasks in the in-memory list

**Parameters**: None

**Success Response**:
```
--- Task List ---
ID  | Status | Title                    | Description
----|--------|--------------------------|-------------------
1   | [ ]    | Sample task              | Sample description
2   | [✓]    | Completed task           |
3   | [ ]    | Another task             | Another description
```

**Error Responses**:
- If no tasks exist: "No tasks found."

### 3. Update Task
```
python todo.py update <id> <new_title> [new_description]
```

**Description**: Updates the title and/or description of an existing task

**Parameters**:
- `id` (integer, required): The task ID to update
- `new_title` (string, required): The new task title
- `new_description` (string, optional): The new task description

**Success Response**:
```
Task updated successfully!
ID: {id}
Title: {new_title}
Description: {new_description}
Status: {status} (unchanged)
```

**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID {id} not found"
- If new title is empty: "Error: Title cannot be empty"
- If new title exceeds 255 characters: "Error: Title must be 255 characters or less"

### 4. Delete Task
```
python todo.py delete <id>
```

**Description**: Removes a task from the in-memory list

**Parameters**:
- `id` (integer, required): The task ID to delete

**Success Response**:
```
Task deleted successfully!
ID: {id}
Title: {title}
```

**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID {id} not found"

### 5. Mark Task Complete
```
python todo.py complete <id>
```

**Description**: Marks a task as complete

**Parameters**:
- `id` (integer, required): The task ID to mark complete

**Success Response**:
```
Task marked as complete!
ID: {id}
Title: {title}
```

**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID {id} not found"

### 6. Mark Task Incomplete
```
python todo.py incomplete <id>
```

**Description**: Marks a task as incomplete

**Parameters**:
- `id` (integer, required): The task ID to mark incomplete

**Success Response**:
```
Task marked as incomplete!
ID: {id}
Title: {title}
```

**Error Responses**:
- If task ID doesn't exist: "Error: Task with ID {id} not found"

## Common Error Responses

- **Invalid command**: "Error: Unknown command. Use 'python todo.py --help' for available commands"
- **Missing arguments**: "Error: Missing required arguments. Use 'python todo.py --help' for usage information"
- **Invalid ID format**: "Error: Invalid task ID. Please provide a valid integer."

## Output Format

- All success messages go to stdout
- All error messages go to stderr
- Status indicators: [✓] for complete, [ ] for incomplete
- Tabular format for task lists where appropriate