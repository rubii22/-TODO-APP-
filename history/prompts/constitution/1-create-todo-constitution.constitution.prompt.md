---
id: 1
title: Create Todo Constitution
stage: constitution
date: 2025-12-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Dell
command: /sp.constitution
labels: [constitution, todo, python, spec-driven]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
  - .specify/templates/spec-template.md
  - .specify/templates/tasks-template.md
tests:
  - none
---

## Prompt

```text
/sp.constitution

Project: Todo In-Memory Python Console Application

Objective:
Build a clean, spec-driven, command-line Todo application in Python that stores all tasks in memory and demonstrates core CRUD-style functionality using Claude Code and Spec-Kit Plus.

---

Core Principles:
- Spec-driven development using Spec-Kit Plus
- Deterministic behavior and correctness
- Clean, readable, and maintainable Python code
- Explicit and predictable CLI interactions
- Minimalism (only required functionality)

---

Key Standards:
- No code may be written before an approved specification exists
- Each feature must have its own spec file
- Specs must clearly define:
  - Purpose
  - Inputs
  - Outputs
  - Validation rules
  - Edge cases
- All logic must be testable through CLI behavior
- Follow PEP8 and clean code practices

---

Functional Requirements (Basic Level – Mandatory):

1. Add Task
   - Input: title (required), description (optional)
   - Output: confirmation with assigned task ID
   - Default status: incomplete

2. View Tasks
   - List all tasks currently in memory
   - Display: ID, title, description, status
   - Status indicators:
     - [✓] completed
     - [ ] incomplete

3. Update Task
   - Update title and/or description using task ID
   - Handle invalid IDs gracefully

4. Delete Task
   - Delete task using task ID
   - Confirm successful deletion

5. Mark Task Complete / Incomplete
   - Toggle task completion state by ID
   - Reflect changes immediately

---

Non-Functional Requirements:
- In-memory storage only (no files, no database)
- Console-only application
- Clear error messages for invalid input
- No external state persistence

---

Technology Stack (Strict):
- Python 3.13+
- uv (Astral Python package & environment manager)
- Claude Code (for implementation)
- Spec-Kit Plus (for specs and workflow)

---

Environment & Dependency Rules:
- Project MUST be initialized using `uv init`
- Virtual environment MUST be managed via `uv`
- Dependencies MUST be added using `uv add`
- Application MUST be runnable using uv-managed Python

---

Project Structure Requirements:
- /sp.constitution
- /specs/
  - specs-history/
- /src/
- README.md
- CLAUDE.md

---

Spec-Driven Workflow:
1. Write feature spec using Spec-Kit Plus
2. Review and approve spec
3. Implement feature strictly according to spec
4. Record spec changes in specs-history
5. Repeat per feature

---

Success Criteria:
- All 5 required features implemented
- CLI app runs successfully using uv
- Clean and readable codebase
- Specs clearly reflect final behavior
- Repo is ready for evaluation

---

Out of Scope:
- File or database persistence
- GUI / Web UI
- Advanced task attributes (priority, due date)
- Authentication or multi-user support
```

## Response snapshot

Created the Todo In-Memory Python Console Application Constitution with six core principles:
1. Spec-Driven Development
2. CLI-First Interface
3. Test-First (NON-NEGOTIABLE)
4. In-Memory Storage Only
5. Minimalist Functionality
6. Deterministic Behavior

Also included Additional Constraints, Development Workflow, and Governance sections. Updated templates to align with the new constitution:
- Updated plan-template.md to include constitution checks
- Updated spec-template.md to include constitution requirements
- Updated tasks-template.md to include constitution compliance tasks

## Outcome

- ✅ Impact: Created comprehensive constitution for the Todo application project with alignment across all Spec-Kit Plus templates
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md, .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
- 🔁 Next prompts: Implement features according to the new constitution
- 🧠 Reflection: Constitution provides clear governance framework for spec-driven development of the Todo application

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin feature specification following the new constitution