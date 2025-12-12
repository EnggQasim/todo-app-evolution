# Todo App Evolution - Project Overview

## Purpose
A todo application that evolves from a simple console app to a cloud-native AI-powered chatbot, demonstrating spec-driven development with Claude Code.

## Current Phase
**Phase I**: In-Memory Python Console App

## Phases Overview

| Phase | Description | Status |
|-------|-------------|--------|
| I | In-Memory Console App | In Progress |
| II | Full-Stack Web Application | Pending |
| III | AI-Powered Chatbot | Pending |
| IV | Local Kubernetes Deployment | Pending |
| V | Advanced Cloud Deployment | Pending |

## Phase I Goals
- Implement 5 Basic Level features via console interface
- Use spec-driven development with Claude Code
- Follow clean architecture principles
- Prepare codebase for future phases

## Basic Level Features (Phase I)
1. Add Task - Create new todo items
2. Delete Task - Remove tasks from the list
3. Update Task - Modify existing task details
4. View Task List - Display all tasks
5. Mark as Complete - Toggle task completion status

## Technology Stack (Phase I)
- **Language**: Python 3.13+
- **Package Manager**: UV
- **Testing**: pytest
- **Development**: Claude Code + Spec-Kit Plus

## Directory Structure
```
hackathon-todo/
├── .specify/                 # Spec-Kit Plus configuration
├── .claude/                  # Claude Code subagents and skills
├── specs/                    # Specifications
│   ├── overview.md           # This file
│   ├── features/             # Feature specifications
│   └── ...
├── src/                      # Source code (Phase I)
│   └── todo/
│       ├── __init__.py
│       ├── main.py           # CLI entry point
│       ├── models.py         # Task model
│       ├── services.py       # Business logic
│       └── storage.py        # In-memory storage
├── tests/                    # Test files
├── CLAUDE.md                 # Claude Code instructions
└── README.md                 # Project documentation
```

## Success Criteria
- All 5 basic features implemented and tested
- Clean separation of concerns (models, services, CLI)
- Tests pass for all acceptance scenarios
- Code ready for Phase II extension
