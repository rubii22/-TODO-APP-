# Manual Acceptance Tests: Todo In-Memory Python Console Application

## User Story 1: Add Task

### Test US1-1: Add task with title only
**Given**: I have a fresh todo app
**When**: I run `python src/main.py add "Buy groceries"`
**Then**: The task "Buy groceries" is added to the list with a unique ID and status "incomplete"

### Test US1-2: Add task with title and description
**Given**: I have a todo app with existing tasks
**When**: I run `python src/main.py add "Walk the dog" "Need to walk Fido"`
**Then**: The task "Walk the dog" with description "Need to walk Fido" is added to the list

### Test US1-3: Add task with empty title
**Given**: I have a todo app
**When**: I run `python src/main.py add ""`
**Then**: An error message "Error: Title is required and cannot be empty" is displayed

### Test US1-4: Add task with title exceeding 255 characters
**Given**: I have a todo app
**When**: I run `python src/main.py add "A very long title that exceeds the maximum allowed length of 255 characters by having way too many words that make it exceed the limit for testing purposes"`
**Then**: An error message "Error: Title must be 255 characters or less" is displayed

## User Story 2: View Tasks

### Test US2-1: View tasks when tasks exist
**Given**: I have a todo app with tasks
**When**: I run `python src/main.py view`
**Then**: All tasks are displayed with their ID, title, description, and status

### Test US2-2: View tasks when no tasks exist
**Given**: I have a todo app with no tasks
**When**: I run `python src/main.py view`
**Then**: A message indicating no tasks exist is displayed

## User Story 3: Update Task

### Test US3-1: Update task title
**Given**: I have a todo app with task ID 1
**When**: I run `python src/main.py update 1 "New title"`
**Then**: The task title is updated while preserving completion status

### Test US3-2: Update task title and description
**Given**: I have a todo app with task ID 1
**When**: I run `python src/main.py update 1 "New title" "New description"`
**Then**: Both title and description are updated while preserving completion status

### Test US3-3: Update non-existent task
**Given**: I have a todo app with no task with ID 999
**When**: I run `python src/main.py update 999 "New title"`
**Then**: An error message "Error: Task with ID 999 not found" is displayed

## User Story 4: Delete Task

### Test US4-1: Delete existing task
**Given**: I have a todo app with task ID 1
**When**: I run `python src/main.py delete 1`
**Then**: The task is removed from the list and a confirmation is displayed

### Test US4-2: Delete non-existent task
**Given**: I have a todo app with no tasks
**When**: I run `python src/main.py delete 999`
**Then**: An appropriate error message is displayed

## User Story 5: Mark Task Complete / Incomplete

### Test US5-1: Mark incomplete task as complete
**Given**: I have a todo app with an incomplete task ID 1
**When**: I run `python src/main.py complete 1`
**Then**: The task status changes to complete

### Test US5-2: Mark complete task as incomplete
**Given**: I have a todo app with a completed task ID 1
**When**: I run `python src/main.py incomplete 1`
**Then**: The task status changes to incomplete

### Test US5-3: Mark non-existent task status
**Given**: I have a todo app with no task with ID 999
**When**: I run `python src/main.py complete 999`
**Then**: An error message "Error: Task with ID 999 not found" is displayed