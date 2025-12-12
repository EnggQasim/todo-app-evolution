# Todo App Evolution Constitution
<!-- Hackathon II: From CLI to Cloud-Native AI Systems -->

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
Every feature MUST start with a specification before any code is written.
- Specifications define WHAT to build, not HOW to implement
- All specs MUST be written in Markdown and stored in `/specs` directory
- Claude Code generates implementation from specs - no manual code writing
- Specs MUST include user stories, acceptance criteria, and edge cases
- Implementation is only approved when it passes all spec-defined scenarios

### II. Iterative Evolution
The application evolves through 5 distinct phases, each building on the previous.
- Phase I: In-Memory Console App (Python)
- Phase II: Full-Stack Web App (Next.js + FastAPI + Neon)
- Phase III: AI Chatbot (OpenAI Agents SDK + MCP)
- Phase IV: Local Kubernetes (Minikube + Helm)
- Phase V: Cloud Deployment (DOKS + Kafka + Dapr)
- Each phase MUST be completed before starting the next
- Code from previous phases MUST be preserved and extended

### III. Clean Architecture
Code MUST follow clean architecture principles for maintainability.
- Separation of concerns: models, services, and interfaces are distinct
- Single Responsibility: each module has one clear purpose
- Dependency Injection: dependencies are passed, not created internally
- No business logic in entry points (main.py, routes, CLI handlers)
- All state management is explicit and testable

### IV. Test-First Validation
All features MUST have tests that validate spec compliance.
- Tests are written from acceptance criteria in specifications
- Red-Green cycle: tests fail first, then implementation makes them pass
- Edge cases from specs MUST have corresponding test cases
- Integration tests for cross-component functionality
- Tests MUST be runnable via `pytest` or equivalent

### V. Reusable Intelligence
Claude Code subagents and skills MUST be created for repeatable patterns.
- Subagents handle domain-specific tasks (spec-writing, API design, deployment)
- Skills provide reusable templates and scaffolding
- Both stored in `.claude/` directory and version controlled
- Skills are invokable across all phases of the project
- Documentation for each subagent and skill is mandatory

### VI. Cloud-Native Ready
All code MUST be designed for eventual containerization and orchestration.
- No hardcoded paths or environment-specific values
- Configuration via environment variables
- Stateless services where possible (state in database)
- Health checks and graceful shutdown support
- Logging to stdout/stderr in structured format

## Technology Stack

### Phase I
- **Runtime**: Python 3.13+
- **Package Manager**: UV
- **Testing**: pytest

### Phase II-V (Cumulative)
- **Frontend**: Next.js 16+ (App Router), TypeScript, Tailwind CSS
- **Backend**: FastAPI, SQLModel, Pydantic
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT
- **AI Framework**: OpenAI Agents SDK, Official MCP SDK
- **Containerization**: Docker, Docker Compose
- **Orchestration**: Kubernetes, Helm, Minikube
- **Event Streaming**: Kafka (Redpanda)
- **Runtime Abstraction**: Dapr

## Development Workflow

### Feature Development Cycle
1. Write specification in `/specs/features/`
2. Get spec approved (review acceptance criteria)
3. Generate implementation using Claude Code
4. Run tests to validate implementation
5. Refactor if needed while keeping tests green
6. Document any deviations from spec

### Commit Standards
- Commits MUST reference the spec or feature being implemented
- Format: `<type>(<scope>): <description>`
- Types: feat, fix, docs, spec, test, refactor, deploy
- All commits signed with Claude Code attribution

## Governance

- This Constitution supersedes all ad-hoc development decisions
- Amendments require documentation update and version bump
- Non-compliance blocks PR merges
- Spec-to-implementation traceability is mandatory
- Use CLAUDE.md for runtime development guidance

**Version**: 1.0.0 | **Ratified**: 2025-12-12 | **Last Amended**: 2025-12-12
