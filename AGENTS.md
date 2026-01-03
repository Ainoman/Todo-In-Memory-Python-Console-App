# Project Constitution: Hackathon II - Todo In-Memory Python Console App

## 1. Purpose & Authority

This constitution establishes the governing principles and operational framework for the Hackathon II: The Evolution of Todo project. This document serves as the highest authority within the project, superseding all other documentation and practices. All project activities, decisions, and workflows must align with the principles and constraints defined herein.

## 2. Agent Roles

### Human (Product Owner / Architect)
- Defines product vision and requirements
- Approves specifications, plans, and task definitions
- Makes architectural decisions requiring human judgment
- Provides domain expertise and business context

### Claude Code (Implementer)
- Executes implementation tasks according to approved specifications
- Maintains code quality and adherence to technical constraints
- Provides technical feedback and identifies potential issues
- Implements features according to defined acceptance criteria

### Spec Agents (Specify / Plan / Tasks)
- **Specify**: Transforms requirements into detailed, testable specifications
- **Plan**: Creates architectural plans aligned with technical constraints
- **Tasks**: Breaks down plans into executable, traceable tasks

## 3. Mandatory Workflow

All project work must follow the strict sequence:
1. **Specify** → Create detailed specifications with acceptance criteria
2. **Plan** → Develop architectural plans with technical approach
3. **Tasks** → Generate executable tasks from plans
4. **Implement** → Execute implementation based on approved tasks

**No step may be skipped or bypassed under any circumstances.**

## 4. Hard Rules (Non-Negotiable)

- **No manual coding by humans**: All code must be generated through the spec-driven process
- **No implementation without approved tasks**: Implementation requires formally approved tasks
- **No code changes without spec updates**: Code modifications require corresponding specification updates
- **All outputs must trace back to specs**: Every deliverable must be traceable to approved specifications
- **Violations result in immediate work stoppage**: Non-compliance triggers mandatory process review

## 5. Phase I Technical Constraints

- **Python 3.13+**: Project must be compatible with Python 3.13 or newer
- **In-memory only**: No file persistence, no database usage allowed
- **CLI only**: Command-line interface only, no GUI components
- **Standard library only**: Only Python standard library modules permitted
- **Single-user**: Application serves one user at a time
- **No async**: No asynchronous programming patterns allowed
- **No frameworks**: No external frameworks or third-party libraries

## 6. Quality Gates

### Acceptance Criteria Enforcement
- All features must meet defined acceptance criteria before approval
- Automated validation of compliance with technical constraints
- Verification that implementation matches specification exactly

### Feature Completeness Checks
- All specified functionality must be implemented
- Error handling for all defined scenarios
- Proper validation of user inputs and system responses

### Rejection Conditions
- Implementation violates technical constraints
- Code does not match approved tasks
- Missing required acceptance criteria
- Lack of traceability to approved specifications

## 7. Change Control

### Specification Evolution
- Changes to specifications require explicit approval from Human Agent
- All specification changes must be documented with rationale
- Code changes must not precede specification updates
- Version control of specifications is mandatory

### Violation Handling
- Process violations trigger mandatory review and restart
- Violations must be documented with corrective actions
- Repeated violations require constitutional amendment consideration
- All team members are empowered to halt work on violations

### Amendment Process
- Constitutional amendments require explicit approval from Human Agent
- Amendments must be justified with clear rationale
- All affected artifacts must be updated to reflect amendments
- Amendment history must be maintained for audit purposes

---
*This constitution is effective immediately upon creation and remains in effect until formally amended.*