---
name: openai-agents-template
description: "Generate AI agents using OpenAI Agents SDK. Integrates with MCP servers for tool execution and manages conversation state. Use when building AI chatbot functionality."
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
---

# OpenAI Agents Template Skill

## What This Does
Provides templates for building AI agents using the OpenAI Agents SDK that can use MCP tools to perform actions.

## When to Use This
- Building AI chatbot interfaces
- Integrating MCP tools with language models
- Managing multi-turn conversations
- Creating stateless chat endpoints

## Templates

### Agent Definition
```python
from agents import Agent, Runner, ModelSettings
from agents.mcp import MCPServerStdio

# Define the MCP server connection
mcp_server = MCPServerStdio(
    name="todo-mcp",
    command="python",
    args=["mcp_server.py"],
)

# Create the agent with MCP tools
agent = Agent(
    name="todo-assistant",
    instructions="""You are a helpful task management assistant.
    You help users manage their todo list through natural language.

    When users want to:
    - Add tasks: Use the add_task tool
    - See tasks: Use the list_tasks tool
    - Complete tasks: Use the complete_task tool
    - Delete tasks: Use the delete_task tool
    - Update tasks: Use the update_task tool

    Always confirm actions with friendly responses.
    If a task operation fails, explain what went wrong.""",
    mcp_servers=[mcp_server],
    model_settings=ModelSettings(
        model="gpt-4o-mini",
        temperature=0.7,
    ),
)
```

### Stateless Chat Endpoint
```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from agents import Runner
from sqlmodel import Session, select
from models import Conversation, Message
from db import get_session

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    conversation_id: int | None = None

class ChatResponse(BaseModel):
    conversation_id: int
    response: str
    tool_calls: list[dict]

@router.post("/{user_id}/chat", response_model=ChatResponse)
async def chat(user_id: str, request: ChatRequest):
    with next(get_session()) as session:
        # Get or create conversation
        if request.conversation_id:
            conversation = session.get(Conversation, request.conversation_id)
            if not conversation or conversation.user_id != user_id:
                raise HTTPException(status_code=404, detail="Conversation not found")
        else:
            conversation = Conversation(user_id=user_id)
            session.add(conversation)
            session.commit()
            session.refresh(conversation)

        # Load conversation history
        messages = session.exec(
            select(Message)
            .where(Message.conversation_id == conversation.id)
            .order_by(Message.created_at)
        ).all()

        history = [
            {"role": msg.role, "content": msg.content}
            for msg in messages
        ]

        # Add new user message
        user_message = Message(
            conversation_id=conversation.id,
            role="user",
            content=request.message,
        )
        session.add(user_message)

        # Run agent
        runner = Runner(agent=agent)
        result = await runner.run(
            messages=history + [{"role": "user", "content": request.message}],
            context={"user_id": user_id},
        )

        # Save assistant response
        assistant_message = Message(
            conversation_id=conversation.id,
            role="assistant",
            content=result.content,
        )
        session.add(assistant_message)
        session.commit()

        return ChatResponse(
            conversation_id=conversation.id,
            response=result.content,
            tool_calls=[
                {"tool": tc.tool, "args": tc.args, "result": tc.result}
                for tc in result.tool_calls
            ],
        )
```

### Database Models for Chat
```python
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, List

class Conversation(SQLModel, table=True):
    __tablename__ = "conversations"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    messages: List["Message"] = Relationship(back_populates="conversation")

class Message(SQLModel, table=True):
    __tablename__ = "messages"

    id: Optional[int] = Field(default=None, primary_key=True)
    conversation_id: int = Field(foreign_key="conversations.id", index=True)
    role: str  # "user" or "assistant"
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    conversation: Optional[Conversation] = Relationship(back_populates="messages")
```

### Agent Behavior Configuration
```python
AGENT_INSTRUCTIONS = """
You are a helpful task management assistant for the Todo app.

## Personality
- Friendly and encouraging
- Concise but helpful
- Confirm all actions

## Tool Usage Guidelines

### Adding Tasks
When user mentions adding/creating/remembering something:
- Extract the task title from their message
- Ask for clarification if the task is ambiguous
- Confirm after creation

### Listing Tasks
When user asks to see/show/list tasks:
- Default to showing all tasks
- Mention the count
- Organize by status if mixed

### Completing Tasks
When user says done/complete/finished:
- Identify the task (by ID or title matching)
- Confirm completion with celebration

### Deleting Tasks
When user says delete/remove/cancel:
- Confirm before deleting
- Be understanding if they change their mind

## Error Handling
- If task not found, suggest alternatives
- If operation fails, explain simply
- Never expose technical errors
"""
```

## Conversation Flow
1. Receive user message
2. Fetch conversation history from database
3. Store user message
4. Run agent with history + new message
5. Agent invokes MCP tools as needed
6. Store assistant response
7. Return response to client

## Conventions
- Stateless server design
- Conversation state persisted in database
- MCP tools handle all task operations
- Human-readable agent responses
