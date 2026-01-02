# Data Model: Todo In-Memory Python Console Application

**Feature**: Todo In-Memory Python Console Application
**Date**: 2025-12-31
**Input**: Feature specification requirements

## Task Entity

### Fields

- **id**: Integer (required)
  - Unique identifier for the task
  - Sequentially assigned starting from 1
  - Primary key for task identification

- **title**: String (required)
  - Text description of the task
  - Minimum length: 1 character
  - Maximum length: 255 characters

- **description**: String (optional)
  - Additional details about the task
  - Can be empty or null
  - Maximum length: 1000 characters

- **completed**: Boolean (required)
  - Status indicator for task completion
  - Default value: false (incomplete)
  - Can be toggled between true and false

### Validation Rules

- **ID uniqueness**: Each task must have a unique ID
- **Title requirement**: Title cannot be empty or null
- **Title length**: Title must be between 1 and 255 characters
- **Description length**: Description must not exceed 1000 characters
- **Completion status**: Must be a valid boolean value

### State Transitions

- **Creation**: Task is created with `completed = false`
- **Completion**: Task status changes from `false` to `true`
- **Incompletion**: Task status changes from `true` to `false`

### Relationships

- No direct relationships with other entities (standalone entity)

## In-Memory Storage Structure

### Data Structure

```python
# Using dictionary for O(1) access by ID
tasks = {
    1: {
        "id": 1,
        "title": "Sample task",
        "description": "Sample description",
        "completed": False
    },
    2: {
        "id": 2,
        "title": "Another task",
        "description": "Another description",
        "completed": True
    }
}
```

### ID Generation

- Sequential integer IDs starting from 1
- Next ID calculated as `max(existing_ids) + 1` or 1 if no tasks exist
- IDs persist during application runtime only
- IDs reset to 1 when application restarts

## Operations Impact on Data

- **Add Task**: Creates new entry in the tasks dictionary with next available ID
- **View Tasks**: Reads all entries from the tasks dictionary
- **Update Task**: Modifies specific entry in the tasks dictionary (preserves completion status unless explicitly changed)
- **Delete Task**: Removes specific entry from the tasks dictionary
- **Mark Complete/Incomplete**: Updates the `completed` field of specific entry in the tasks dictionary