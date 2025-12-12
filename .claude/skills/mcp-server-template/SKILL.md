---
name: mcp-server-template
description: "Generate MCP servers using the Official MCP SDK. Creates tools, resources, and prompts with proper type annotations and error handling. Use when building AI-callable tool interfaces."
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
---

# MCP Server Template Skill

## What This Does
Provides templates for building MCP (Model Context Protocol) servers that expose operations as AI-callable tools.

## When to Use This
- Creating AI tool interfaces
- Building chatbot backends
- Exposing CRUD operations to AI agents
- Defining MCP resources and prompts

## Templates

### Basic MCP Server
```python
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
import json

server = Server("todo-mcp")

@server.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="add_task",
            description="Create a new task for the user",
            inputSchema={
                "type": "object",
                "properties": {
                    "user_id": {"type": "string", "description": "User ID"},
                    "title": {"type": "string", "description": "Task title"},
                    "description": {"type": "string", "description": "Task description (optional)"},
                },
                "required": ["user_id", "title"],
            },
        ),
        Tool(
            name="list_tasks",
            description="Get all tasks for a user",
            inputSchema={
                "type": "object",
                "properties": {
                    "user_id": {"type": "string", "description": "User ID"},
                    "status": {
                        "type": "string",
                        "enum": ["all", "pending", "completed"],
                        "description": "Filter by status",
                    },
                },
                "required": ["user_id"],
            },
        ),
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "add_task":
        result = await add_task(
            arguments["user_id"],
            arguments["title"],
            arguments.get("description"),
        )
        return [TextContent(type="text", text=json.dumps(result))]

    if name == "list_tasks":
        result = await list_tasks(
            arguments["user_id"],
            arguments.get("status", "all"),
        )
        return [TextContent(type="text", text=json.dumps(result))]

    raise ValueError(f"Unknown tool: {name}")

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
```

### Tool Implementation Pattern
```python
from sqlmodel import Session, select
from db import get_session
from models import Task

async def add_task(user_id: str, title: str, description: str | None = None) -> dict:
    """Create a new task and return confirmation."""
    with next(get_session()) as session:
        task = Task(
            user_id=user_id,
            title=title,
            description=description,
        )
        session.add(task)
        session.commit()
        session.refresh(task)

        return {
            "task_id": task.id,
            "status": "created",
            "title": task.title,
            "message": f"Task '{task.title}' created successfully",
        }

async def list_tasks(user_id: str, status: str = "all") -> dict:
    """Get tasks with optional status filter."""
    with next(get_session()) as session:
        statement = select(Task).where(Task.user_id == user_id)

        if status == "pending":
            statement = statement.where(Task.completed == False)
        elif status == "completed":
            statement = statement.where(Task.completed == True)

        tasks = session.exec(statement).all()

        return {
            "count": len(tasks),
            "tasks": [
                {
                    "id": t.id,
                    "title": t.title,
                    "completed": t.completed,
                    "created_at": t.created_at.isoformat(),
                }
                for t in tasks
            ],
        }

async def complete_task(user_id: str, task_id: int) -> dict:
    """Mark a task as complete."""
    with next(get_session()) as session:
        task = session.exec(
            select(Task)
            .where(Task.id == task_id)
            .where(Task.user_id == user_id)
        ).first()

        if not task:
            return {
                "task_id": task_id,
                "status": "error",
                "message": "Task not found",
            }

        task.completed = True
        session.add(task)
        session.commit()

        return {
            "task_id": task.id,
            "status": "completed",
            "title": task.title,
            "message": f"Task '{task.title}' marked as complete",
        }
```

### Required Tools for Todo App

| Tool | Purpose | Parameters |
|------|---------|------------|
| add_task | Create new task | user_id, title, description? |
| list_tasks | Get user's tasks | user_id, status? |
| complete_task | Mark task done | user_id, task_id |
| delete_task | Remove task | user_id, task_id |
| update_task | Modify task | user_id, task_id, title?, description? |

## Error Handling
```python
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    try:
        # Tool implementation
        result = await process_tool(name, arguments)
        return [TextContent(type="text", text=json.dumps(result))]
    except ValueError as e:
        return [TextContent(type="text", text=json.dumps({
            "status": "error",
            "message": str(e),
        }))]
    except Exception as e:
        return [TextContent(type="text", text=json.dumps({
            "status": "error",
            "message": "An unexpected error occurred",
        }))]
```

## Conventions
- All tools return JSON-serializable dicts
- Include human-readable messages in responses
- Use type hints for parameters
- Handle errors gracefully with informative messages
