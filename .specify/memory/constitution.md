<!--
Sync Impact Report:
Version change: N/A → 1.0.0
Added sections: Core Principles (6), Additional Constraints, Development Workflow, Governance
Modified principles: N/A (new constitution)
Removed sections: N/A
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠ pending
Follow-up TODOs: None
-->
# Todo In-Memory Python Console Application Constitution

## Core Principles

### I. Spec-Driven Development
All code implementation must be preceded by an approved specification. Every feature must have its own spec file that clearly defines purpose, inputs, outputs, validation rules, and edge cases. No code may be written before an approved specification exists.

### II. CLI-First Interface
Every functionality must be accessible through a command-line interface. The application follows standard text I/O protocol: command-line arguments and stdin as input → stdout for output, stderr for errors. Support both human-readable and structured formats where appropriate.

### III. Test-First (NON-NEGOTIABLE)
Test-driven development is mandatory: Tests written → User approved → Tests fail → Then implement. The Red-Green-Refactor cycle must be strictly enforced for all functionality. All logic must be testable through CLI behavior.

### IV. In-Memory Storage Only
All data storage must be in-memory with no external persistence. No files, databases, or external storage systems may be used. The application state exists only during runtime and is cleared when the application terminates.

### V. Minimalist Functionality
Implement only the required core CRUD functionality: Add, View, Update, Delete, and Mark Complete/Incomplete tasks. No additional features beyond the specified 5 core functions are allowed. Follow YAGNI (You Aren't Gonna Need It) principles.

### VI. Deterministic Behavior
All application behavior must be predictable and deterministic. Clear error messages must be provided for invalid input. The application must handle all edge cases gracefully and maintain consistent state throughout execution.

## Additional Constraints

Technology Stack Requirements:
- Python 3.13+ must be used as the primary language
- uv (Astral Python package & environment manager) for dependency management
- Virtual environment must be managed via uv
- Dependencies must be added using uv add
- Application must be runnable using uv-managed Python

Code Quality Standards:
- Follow PEP8 and clean code practices
- Maintain explicit and predictable CLI interactions
- Use clear, readable, and maintainable Python code
- Include proper error handling for all user inputs
- No external state persistence allowed

Project Structure Requirements:
- Source code must be in /src/ directory
- Specifications must be in /specs/ directory
- Specification history must be maintained in /specs-history/
- README.md and CLAUDE.md files must be maintained

## Development Workflow

Specification Process:
1. Write feature specification using Spec-Kit Plus templates
2. Review and approve specification before implementation
3. Implement feature strictly according to approved specification
4. Record specification changes in specs-history directory
5. Repeat per feature following spec-driven workflow

Quality Gates:
- All functionality must be testable through CLI behavior
- Code must follow PEP8 standards
- Error handling must be comprehensive
- CLI interactions must be explicit and predictable
- Implementation must match specification exactly

Review Process:
- Verify compliance with all constitution principles
- Confirm adherence to technology stack requirements
- Validate that only in-memory storage is used
- Ensure all 5 core functions are properly implemented
- Check that no out-of-scope features are added

## Governance

This constitution supersedes all other development practices and must be followed without exception. All pull requests and code reviews must verify compliance with these principles. Any deviation requires explicit constitution amendment.

Amendments to this constitution require:
- Documentation of the change rationale
- Approval from project maintainers
- Migration plan for existing code if applicable
- Updates to all dependent templates and artifacts

All development activities must align with the core principles defined herein. Complexity must be justified against the minimalist functionality principle. Use this constitution as the primary guidance for all development decisions.

**Version**: 1.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
