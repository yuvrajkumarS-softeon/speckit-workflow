<!--
  SYNC IMPACT REPORT
  Version Change: initial → 1.0.0
  Change Type: MAJOR - Initial ratification of constitution
  
  Modified Principles:
  - [NEW] I. Template-First Development
  - [NEW] II. Specification-Driven Development
  - [NEW] III. Modular Component Architecture
  - [NEW] IV. User Experience Priority
  - [NEW] V. Quality & Type Safety
  
  Added Sections:
  - Core Principles (5 principles defined)
  - Development Standards
  - Agent Workflow
  - Governance
  
  Templates Status:
  - ✅ plan-template.md - Includes "Constitution Check" gate
  - ✅ spec-template.md - Aligned with requirement structure
  - ✅ tasks-template.md - Follows modular task organization
  - ⚠ All command files in .github/prompts/ - Review agent-specific guidance
  
  Follow-up TODOs: None
-->

# SpecKit Constitution

## Core Principles

### I. Template-First Development

**All artifacts MUST originate from standardized templates.**

- Every specification, plan, task list, and checklist begins with its corresponding template
  from `.specify/templates/`
- Templates define mandatory sections, structure, and documentation expectations
- Deviation from templates requires explicit justification in the artifact
- Template changes MUST be backward-compatible or include migration guidance

**Rationale**: Templates ensure consistency across features, enable automated validation,
and provide clear expectations for both humans and AI agents. They serve as living
documentation of project standards.

### II. Specification-Driven Development

**No implementation begins without a complete, approved specification.**

- User requirements MUST be captured as independently testable user stories with priorities
  (P1, P2, P3...)
- Specifications MUST include acceptance scenarios in Given-When-Then format
- Each user story MUST be independently valuable and deliverable as a potential MVP
  increment
- Functional requirements MUST be explicitly enumerated and unambiguous; mark unclear
  items with `NEEDS CLARIFICATION`
- Implementation plans MUST pass a Constitution Check gate before proceeding

**Rationale**: Clear specifications prevent scope creep, enable incremental delivery, and
ensure all stakeholders share a common understanding before committing resources.

### III. Modular Component Architecture

**Every component MUST have a single, well-defined responsibility.**

- Components MUST be independently testable without requiring the full system
- Clear interfaces with explicit input/output contracts are mandatory
- Dependencies MUST be documented and minimized
- Shared functionality MUST be extracted into reusable modules, not duplicated
- File organization MUST reflect logical boundaries (e.g., `models/`, `services/`,
  `cli/`, `lib/`)

**Rationale**: Single-responsibility components improve testability, reusability, and
maintainability. They enable parallel development and reduce cognitive load when
reasoning about system behavior.

### IV. User Experience Priority

**All interfaces — CLI, UI, documentation — MUST prioritize intuitive usability.**

- User workflows MUST be optimized for common paths; minimize required steps
- Error messages MUST be actionable, stating what went wrong and how to fix it
- Loading states and progress indicators are mandatory for operations >1 second
- Accessibility standards MUST be followed (keyboard navigation, screen reader support,
  color contrast)
- Setup instructions MUST include clear prerequisites, step-by-step guidance, and demo
  data where applicable

**Rationale**: Software value is realized only when users can effectively accomplish
their goals. Intuitive UX reduces training costs, support burden, and user frustration.

### V. Quality & Type Safety

**Code MUST be maintainable, validated, and resilient.**

- Type hints/annotations are mandatory in all function signatures and complex data
  structures
- Input validation MUST occur at system boundaries (API endpoints, CLI entry points,
  file parsing)
- Error handling MUST be comprehensive; no silent failures
- Critical paths MUST have automated tests (unit, integration, or contract tests as
  appropriate)
- Code formatting and linting MUST be automated and enforced in CI

**Rationale**: Type safety catches errors at development time rather than runtime.
Comprehensive validation and error handling prevent cascading failures and improve
debugging. Automated quality checks maintain consistency across contributors.

## Development Standards

**Technology Choices**:

- Prefer established, well-documented frameworks over custom solutions
- Use idiomatic patterns for the chosen language/framework
- Document technology constraints in `plan.md` (language version, dependencies, platform
  targets)

**Documentation Requirements**:

- READMEs MUST include setup, usage examples, and troubleshooting
- Public APIs MUST have inline documentation (docstrings, comments)
- Complex algorithms MUST include explanatory comments for non-obvious logic
- Configuration options MUST be documented with expected values and effects

**Code Organization**:

- Project structure follows conventions in `plan-template.md` (single/web/mobile
  patterns)
- Tests mirror source structure under `tests/` directory
- Configuration files reside at repository root or in `.specify/` for workflow
  configuration

## Agent Workflow

**Command Sequence**:

1. `/speckit.clarify` → Refine user requirements into structured questions
2. `/speckit.specify` → Generate feature specification with user stories and
   requirements
3. `/speckit.plan` → Create implementation plan with technical context and constitution
   check
4. `/speckit.tasks` → Break plan into atomic, prioritized tasks organized by user story
5. `/speckit.implement` → Execute tasks with test-first approach where specified
6. `/speckit.checklist` → Validate deliverables against constitution and requirements

**Agent Responsibilities**:

- Agents MUST read relevant templates before generating artifacts
- Agents MUST validate outputs against constitution principles
- Agents MUST surface ambiguities as `NEEDS CLARIFICATION` rather than making
  assumptions
- Agents MUST reference prior artifacts (e.g., tasks reference plan, plan references
  spec)

## Governance

**Authority**: This constitution supersedes all other practices, guidelines, and
preferences in conflict with it. When in doubt, constitution principles take precedence.

**Amendment Process**:

- Proposed amendments MUST include rationale and impact analysis
- Version increments follow semantic versioning:
  - **MAJOR**: Backward-incompatible changes (principle removal, redefinition)
  - **MINOR**: Additive changes (new principle, expanded guidance)
  - **PATCH**: Clarifications, typos, non-semantic refinements
- Amendments MUST update this file and propagate changes to dependent templates
- Update the Sync Impact Report (HTML comment at top of file) with each amendment

**Compliance Verification**:

- Constitution Check gate in `plan.md` MUST be completed before implementation
- Violations MUST be justified in the "Complexity Tracking" section of the plan
- Retrospectives SHOULD identify patterns of violations as candidates for principle
  refinement
- Agents performing quality checks (`/speckit.checklist`) MUST validate adherence to
  principles

**Runtime Guidance**: For agent-specific execution details not covered by the
constitution, refer to command prompt files in `.github/prompts/speckit.*.prompt.md`.

**Version**: 1.0.0 | **Ratified**: 2026-02-16 | **Last Amended**: 2026-02-16
