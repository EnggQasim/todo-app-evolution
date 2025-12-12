---
name: fastapi-scaffold
description: "Generate FastAPI project structure with routes, models, and database configuration. Includes Better Auth JWT integration patterns. Use when building Python backend services."
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
---

# FastAPI Scaffold Skill

## What This Does
Provides templates and patterns for building FastAPI applications with SQLModel, Pydantic, and JWT authentication.

## When to Use This
- Creating new FastAPI routes
- Defining SQLModel database models
- Setting up authentication middleware
- Building service layer classes

## Project Structure
```
backend/
├── main.py              # FastAPI app entry point
├── db.py                # Database connection
├── auth.py              # JWT verification
├── models/
│   ├── __init__.py
│   └── task.py          # SQLModel models
├── routes/
│   ├── __init__.py
│   └── tasks.py         # API routes
├── services/
│   ├── __init__.py
│   └── task_service.py  # Business logic
├── schemas/
│   ├── __init__.py
│   └── task.py          # Pydantic schemas
└── tests/
    └── test_tasks.py
```

## Templates

### main.py
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from db import init_db
from routes import tasks

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="Todo API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks.router, prefix="/api", tags=["tasks"])

@app.get("/health")
async def health():
    return {"status": "healthy"}
```

### models/task.py
```python
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)

class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class TaskCreate(TaskBase):
    pass

class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None

class TaskResponse(TaskBase):
    id: int
    user_id: str
    completed: bool
    created_at: datetime
    updated_at: datetime
```

### routes/tasks.py
```python
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from typing import List
from db import get_session
from models.task import Task, TaskCreate, TaskUpdate, TaskResponse
from services.task_service import TaskService

router = APIRouter()

@router.get("/{user_id}/tasks", response_model=List[TaskResponse])
async def get_tasks(
    user_id: str,
    session: Session = Depends(get_session)
):
    service = TaskService(session)
    return service.get_all(user_id)

@router.post("/{user_id}/tasks", response_model=TaskResponse, status_code=201)
async def create_task(
    user_id: str,
    task: TaskCreate,
    session: Session = Depends(get_session)
):
    service = TaskService(session)
    return service.create(user_id, task)
```

### services/task_service.py
```python
from sqlmodel import Session, select
from models.task import Task, TaskCreate, TaskUpdate
from fastapi import HTTPException

class TaskService:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self, user_id: str) -> list[Task]:
        statement = select(Task).where(Task.user_id == user_id)
        return self.session.exec(statement).all()

    def create(self, user_id: str, task_data: TaskCreate) -> Task:
        task = Task(**task_data.model_dump(), user_id=user_id)
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task
```

### db.py
```python
from sqlmodel import SQLModel, Session, create_engine
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo.db")
engine = create_engine(DATABASE_URL, echo=True)

def init_db():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
```

## Conventions
- Use type hints everywhere
- Pydantic models for request/response validation
- Service layer for business logic
- Dependency injection for database sessions
- HTTPException for API errors
