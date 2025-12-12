# Todo App Evolution - Claude Code Instructions

## Project Overview
This is the **Hackathon II** project: "The Evolution of Todo - Mastering Spec-Driven Development & Cloud Native AI". The application evolves through 5 phases from a console app to a cloud-native AI chatbot.

## Current Phase
**Phase I**: In-Memory Python Console App (Basic Level Features)

## Technology Stack

### Phase I
- **Language**: Python 3.13+
- **Package Manager**: UV
- **Testing**: pytest

### Future Phases (II-V)
- **Frontend**: Next.js 16+, TypeScript, Tailwind CSS
- **Backend**: FastAPI, SQLModel, Neon PostgreSQL
- **Authentication**: Better Auth with JWT
- **AI**: OpenAI Agents SDK, Official MCP SDK
- **Deployment**: Docker, Kubernetes, Helm, Dapr, Kafka

## Project Structure
```
hackathon-todo/
├── .specify/                 # Spec-Kit Plus configuration
│   └── memory/
│       └── constitution.md   # Project constitution
├── .claude/                  # Claude Code configuration
│   ├── agents/              # Custom subagents (8 total)
│   └── skills/              # Reusable skills (10 total)
├── specs/                   # Specifications (read first!)
│   ├── overview.md          # Project overview
│   └── features/            # Feature specifications
├── src/todo/                # Phase I source code
│   ├── models.py            # Task data model
│   ├── storage.py           # In-memory storage
│   ├── services.py          # Business logic
│   ├── cli.py               # Console interface
│   └── main.py              # Entry point
├── tests/                   # Test files
├── pyproject.toml           # UV project config
└── README.md                # Setup instructions
```

## Development Workflow

### Spec-Driven Development (MANDATORY)
1. **Read specs first**: Always check `/specs/` before implementing
2. **Write spec before code**: New features need specs in `/specs/features/`
3. **Generate with Claude**: Use specifications to guide implementation
4. **Test against acceptance criteria**: Tests must validate spec scenarios

### Commands
```bash
# Run the app
uv run todo

# Run tests
uv run pytest -v

# Run specific test file
uv run pytest tests/test_models.py -v
```

## Subagents Available
Use these subagents for specialized tasks:

| Subagent | Purpose |
|----------|---------|
| `spec-writer` | Create feature/API/database specs |
| `api-designer` | Design REST and MCP tool interfaces |
| `frontend-developer` | Next.js components and pages |
| `backend-developer` | FastAPI services with SQLModel |
| `mcp-builder` | MCP servers for AI tools |
| `docker-deployer` | Dockerfiles and compose configs |
| `k8s-deployer` | Helm charts and K8s manifests |
| `dapr-integrator` | Dapr components and Kafka events |

## Skills Available
Reusable templates in `.claude/skills/`:

- `spec-kit-workflow` - Specification templates
- `fastapi-scaffold` - FastAPI project patterns
- `nextjs-scaffold` - Next.js App Router patterns
- `sqlmodel-schema` - Database model templates
- `mcp-server-template` - MCP server patterns
- `openai-agents-template` - AI agent patterns
- `helm-chart-generator` - Kubernetes Helm charts
- `dockerfile-generator` - Container configurations
- `dapr-component-generator` - Dapr YAML configs
- `kafka-event-schema` - Event schema definitions

## Code Conventions

### Python (Phase I)
- Use type hints for all functions
- Dataclasses for models
- Service layer for business logic
- Clear separation: models → storage → services → cli
- Tests use pytest with descriptive names

### Naming
- Files: snake_case (`task_service.py`)
- Classes: PascalCase (`TaskService`)
- Functions: snake_case (`add_task`)
- Constants: UPPER_SNAKE (`MAX_TITLE_LENGTH`)

## Constitution Rules
The project constitution at `.specify/memory/constitution.md` defines:
1. Spec-Driven Development (NON-NEGOTIABLE)
2. Iterative Evolution (5 phases)
3. Clean Architecture
4. Test-First Validation
5. Reusable Intelligence
6. Cloud-Native Ready

**Always reference the constitution before making architectural decisions.**

## Phase I Features (Basic Level)
- [x] Add Task - Create new todo items
- [x] Delete Task - Remove tasks from the list
- [x] Update Task - Modify existing task details
- [x] View Task List - Display all tasks
- [x] Mark as Complete - Toggle task completion status

## Next Steps (Phase II)
- Full-Stack Web Application
- Next.js frontend with App Router
- FastAPI backend with SQLModel
- Neon PostgreSQL database
- Better Auth authentication
