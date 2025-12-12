# Todo App Evolution

**Hackathon II: The Evolution of Todo - Mastering Spec-Driven Development & Cloud Native AI**

A todo application that evolves from a simple console app to a cloud-native AI-powered chatbot, demonstrating spec-driven development with Claude Code.

## Current Phase: I - In-Memory Console App ✅

This phase implements the **Basic Level** features:
- **Add Task** - Create new todo items with title and description
- **View Tasks** - Display all tasks with status indicators
- **Update Task** - Modify existing task details
- **Mark Complete** - Toggle task completion status
- **Delete Task** - Remove tasks from the list

### Test Results
```
68 tests passing
├── test_models.py    (21 tests)
├── test_services.py  (25 tests)
└── test_storage.py   (22 tests)
```

## Prerequisites

- Python 3.13+
- [UV](https://docs.astral.sh/uv/) - Python package manager

### Installing UV

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Quick Start

```bash
# Clone the repository
git clone <repository-url>
cd 02_to_do_hackathon

# Install dependencies
uv sync

# Run the application
uv run python -m todo.main

# Or use the script alias
uv run todo
```

## Usage

After starting the app, you'll see the main menu:

```
╔════════════════════════════════════════════════════╗
║     Welcome to Todo App - Phase I Console          ║
║     Manage your tasks efficiently!                 ║
╚════════════════════════════════════════════════════╝

╔════════════════════════════════════╗
║         TODO APP - MAIN MENU       ║
╠════════════════════════════════════╣
║  1. Add Task                       ║
║  2. View Tasks                     ║
║  3. Update Task                    ║
║  4. Mark Complete/Incomplete       ║
║  5. Delete Task                    ║
║  6. Exit                           ║
╚════════════════════════════════════╝
```

### Adding a Task
1. Select option `1`
2. Enter task title (required, 1-200 characters)
3. Enter description (optional, up to 1000 characters)

### Viewing Tasks
Select option `2` to see all tasks with:
- Completion status `[ ]` or `[x]`
- Task ID and title
- Description (if provided)
- Creation date

```
📋 YOUR TASKS
--------------------------------------------------
[ ] 1. Buy groceries
      └─ Milk, eggs, bread
      └─ Created: 2025-12-12 10:30
[x] 2. Complete homework
      └─ Created: 2025-12-12 09:15
--------------------------------------------------
Total: 2 tasks | Completed: 1 | Pending: 1
```

### Updating a Task
1. Select option `3`
2. Enter task ID
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)

### Marking Complete/Incomplete
1. Select option `4`
2. Enter task ID
3. Task completion status will toggle

### Deleting a Task
1. Select option `5`
2. Enter task ID
3. Confirm deletion with `y`

### Exiting
- Select option `6` to exit gracefully
- Or press `Ctrl+C` at any time

## Running Tests

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run specific test file
uv run pytest tests/test_models.py -v

# Run with coverage (requires pytest-cov)
uv run pytest --cov=src/todo
```

## Project Structure

```
02_to_do_hackathon/
├── .specify/                      # Spec-Kit Plus configuration
│   ├── memory/
│   │   └── constitution.md        # Project constitution
│   ├── scripts/                   # Automation scripts
│   └── templates/                 # Document templates
├── .claude/                       # Claude Code configuration
│   ├── agents/                    # Custom subagents (8)
│   └── skills/                    # Reusable skills (10)
├── specs/
│   └── 001-console-todo-app/      # Phase I specification
│       ├── spec.md                # Feature specification
│       ├── plan.md                # Implementation plan
│       ├── research.md            # Technical decisions
│       ├── data-model.md          # Entity definitions
│       ├── tasks.md               # Task breakdown (57 tasks)
│       ├── quickstart.md          # Integration guide
│       ├── contracts/
│       │   └── cli-interface.md   # CLI contract
│       └── checklists/
│           └── requirements.md    # Quality checklist
├── history/
│   └── prompts/                   # Prompt History Records (PHR)
│       └── 001-console-todo-app/  # 4 PHRs for Phase I
├── src/todo/                      # Source code
│   ├── __init__.py                # Package marker (v0.1.0)
│   ├── models.py                  # Task dataclass
│   ├── storage.py                 # In-memory TaskStorage
│   ├── services.py                # TaskService + OperationResult
│   ├── cli.py                     # TodoCLI console interface
│   └── main.py                    # Entry point
├── tests/                         # Test files (68 tests)
│   ├── test_models.py             # Model unit tests
│   ├── test_storage.py            # Storage unit tests
│   └── test_services.py           # Service unit tests
├── pyproject.toml                 # UV project configuration
├── CLAUDE.md                      # Claude Code instructions
└── README.md                      # This file
```

## Architecture

The application follows clean architecture with 4 layers:

```
┌─────────────────────────────────────────────────────────┐
│                     CLI Layer                           │
│                    (cli.py)                             │
│         Menu display, input handling, output            │
└─────────────────────┬───────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────┐
│                  Service Layer                          │
│                 (services.py)                           │
│      Business logic, validation, OperationResult        │
└─────────────────────┬───────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────┐
│                  Storage Layer                          │
│                 (storage.py)                            │
│         CRUD operations, ID generation, queries         │
└─────────────────────┬───────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────┐
│                   Model Layer                           │
│                  (models.py)                            │
│          Task dataclass, validation, display            │
└─────────────────────────────────────────────────────────┘
```

### Layer Responsibilities

| Layer | File | Responsibility |
|-------|------|----------------|
| **Model** | `models.py` | Task dataclass with validation (title, description limits) |
| **Storage** | `storage.py` | In-memory dict storage, auto-incrementing IDs |
| **Service** | `services.py` | Business logic, returns OperationResult for user-friendly messages |
| **CLI** | `cli.py` | Menu-driven interface, input/output handling |

## Spec-Driven Development

This project uses spec-driven development with Claude Code:

### Workflow Commands
```bash
/sp.specify  → Create feature specification
/sp.plan     → Create implementation plan
/sp.tasks    → Generate task breakdown
/sp.implement → Execute tasks
```

### Documentation Trail
1. **Specification** (`spec.md`) - User stories, acceptance criteria
2. **Plan** (`plan.md`) - Architecture, technology decisions
3. **Research** (`research.md`) - Technical decisions resolved
4. **Data Model** (`data-model.md`) - Entity definitions
5. **Contracts** (`contracts/`) - Interface contracts
6. **Tasks** (`tasks.md`) - Implementation breakdown
7. **PHR** (`history/prompts/`) - Prompt history records

## Phases Overview

| Phase | Description | Status |
|-------|-------------|--------|
| I | In-Memory Console App | ✅ **Complete** |
| II | Full-Stack Web Application | Pending |
| III | AI-Powered Chatbot | Pending |
| IV | Local Kubernetes Deployment | Pending |
| V | Advanced Cloud Deployment | Pending |

## Technologies by Phase

### Phase I (Complete) ✅
- Python 3.13+
- UV package manager
- pytest (68 tests)
- dataclass for models

### Phase II (Next)
- Next.js 15+ (Frontend)
- FastAPI (Backend)
- SQLModel (ORM)
- Neon PostgreSQL
- Better Auth

### Phase III
- OpenAI Agents SDK
- Official MCP SDK
- OpenAI ChatKit

### Phase IV
- Docker
- Minikube
- Helm Charts
- kubectl-ai, kagent

### Phase V
- DigitalOcean DOKS / GKE / AKS
- Kafka (Redpanda)
- Dapr

## Key Features

### Task Entity
```python
@dataclass
class Task:
    id: int                    # Auto-generated, positive integer
    title: str                 # Required, 1-200 characters
    description: Optional[str] # Optional, 0-1000 characters
    completed: bool            # Default: False
    created_at: datetime       # Auto-generated
    updated_at: datetime       # Auto-updated on changes
```

### Validation Rules
- Title cannot be empty
- Title max 200 characters
- Description max 1000 characters
- IDs are never reused after deletion

### Error Handling
- All operations return `OperationResult` with success/failure status
- User-friendly error messages
- Graceful handling of Ctrl+C and EOF

## Contributing

This is a hackathon project following spec-driven development:

1. Read the constitution at `.specify/memory/constitution.md`
2. Write specifications before implementing features
3. Use `/sp.*` commands for workflow
4. Ensure all tests pass
5. Create PHR for each significant prompt

## License

MIT License - See LICENSE file for details.

---

**Built with Claude Code and Spec-Driven Development for Panaversity Hackathon II**
