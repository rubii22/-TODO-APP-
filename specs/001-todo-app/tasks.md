---
description: "Task list for Todo In-Memory Python Console Application"
---

# Tasks: Todo In-Memory Python Console Application

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan with src/, models/, services/, cli/ directories
- [x] T002 [P] Initialize Python project with proper configuration
- [x] T003 [P] Set up uv for dependency management

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Create Task model in src/models/task.py with id, title, description, completed fields and validation
- [x] T005 [P] Create TaskService in src/services/task_service.py with in-memory storage dictionary
- [x] T006 [P] Set up CLI argument parsing framework in src/main.py
- [x] T007 Create base CLI interface in src/cli/cli.py
- [x] T008 Configure error handling and user-friendly messaging system

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks to their todo list with required title and optional description

**Independent Test**: Can be fully tested by running the command to add a task and verifying it appears in the task list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T009 [P] [US1] Manual test for add command in tests/manual/acceptance_tests.md
- [x] T010 [P] [US1] Unit test for TaskService add_task method

### Implementation for User Story 1

- [x] T011 [P] [US1] Implement TaskService.add_task() method in src/services/task_service.py
- [x] T012 [US1] Implement CLI add command handler in src/cli/cli.py
- [x] T013 [US1] Add CLI routing for add command in src/main.py
- [x] T014 [US1] Add validation for title (required, 1-255 chars) in src/models/task.py
- [x] T015 [US1] Add success response format for add operation per contract spec

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View Tasks (Priority: P1)

**Goal**: Enable users to view all their tasks with ID, title, description, and status indicators

**Independent Test**: Can be fully tested by adding tasks and then viewing them to confirm they display correctly.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T016 [P] [US2] Manual test for view command in tests/manual/acceptance_tests.md
- [x] T017 [P] [US2] Unit test for TaskService get_all_tasks method

### Implementation for User Story 2

- [x] T018 [P] [US2] Implement TaskService.get_all_tasks() method in src/services/task_service.py
- [x] T019 [US2] Implement CLI view command handler in src/cli/cli.py
- [x] T020 [US2] Add CLI routing for view command in src/main.py
- [x] T021 [US2] Add tabular output format for task list per contract spec
- [x] T022 [US2] Add status indicators ([✓] for complete, [ ] for incomplete) per contract spec

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Enable users to update task titles and descriptions while preserving completion status

**Independent Test**: Can be fully tested by updating a task and verifying the changes are reflected.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T023 [P] [US3] Manual test for update command in tests/manual/acceptance_tests.md
- [x] T024 [P] [US3] Unit test for TaskService update_task method

### Implementation for User Story 3

- [x] T025 [P] [US3] Implement TaskService.update_task() method in src/services/task_service.py
- [x] T026 [US3] Implement CLI update command handler in src/cli/cli.py
- [x] T027 [US3] Add CLI routing for update command in src/main.py
- [x] T028 [US3] Add validation for update parameters (title required, 1-255 chars) in src/models/task.py
- [x] T029 [US3] Preserve completion status during update per requirement AR-004

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---
## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Enable users to delete tasks from their todo list

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T030 [P] [US4] Manual test for delete command in tests/manual/acceptance_tests.md
- [x] T031 [P] [US4] Unit test for TaskService delete_task method

### Implementation for User Story 4

- [x] T032 [P] [US4] Implement TaskService.delete_task() method in src/services/task_service.py
- [x] T033 [US4] Implement CLI delete command handler in src/cli/cli.py
- [x] T034 [US4] Add CLI routing for delete command in src/main.py
- [x] T035 [US4] Add error handling for non-existent tasks per requirement AR-005

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---
## Phase 7: User Story 5 - Mark Task Complete / Incomplete (Priority: P1)

**Goal**: Enable users to mark tasks as complete or incomplete to track progress

**Independent Test**: Can be fully tested by toggling task completion status and verifying the change.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T036 [P] [US5] Manual test for complete/incomplete commands in tests/manual/acceptance_tests.md
- [x] T037 [P] [US5] Unit test for TaskService mark_complete/mark_incomplete methods

### Implementation for User Story 5

- [x] T038 [P] [US5] Implement TaskService.mark_complete() method in src/services/task_service.py
- [x] T039 [P] [US5] Implement TaskService.mark_incomplete() method in src/services/task_service.py
- [x] T040 [US5] Implement CLI complete command handler in src/cli/cli.py
- [x] T041 [US5] Implement CLI incomplete command handler in src/cli/cli.py
- [x] T042 [US5] Add CLI routing for complete/incomplete commands in src/main.py

**Checkpoint**: All user stories should now be independently functional

---
[Add more user story phases as needed, following the same pattern]

---
## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T043 [P] Documentation updates in docs/
- [x] T044 Code cleanup and refactoring
- [x] T045 Performance optimization across all stories
- [x] T046 [P] Additional unit tests (if requested) in tests/unit/
- [x] T047 Security hardening
- [x] T048 Run quickstart.md validation
- [x] T049 Verify constitution compliance: spec-driven development adherence
- [x] T050 Verify constitution compliance: CLI-first interface functionality
- [x] T051 Verify constitution compliance: in-memory storage only (no external persistence)
- [x] T052 Verify constitution compliance: minimalist functionality (only 5 core functions)
- [x] T053 Verify constitution compliance: deterministic behavior with error handling

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Manual test for add command in tests/manual/acceptance_tests.md"
Task: "Unit test for TaskService add_task method"

# Launch all models for User Story 1 together:
Task: "Implement TaskService.add_task() method in src/services/task_service.py"
Task: "Add CLI routing for add command in src/main.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence