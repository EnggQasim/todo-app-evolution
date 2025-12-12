# Data Model: Full-Stack Web Todo Application

**Feature**: 002-fullstack-web-app | **Date**: 2025-12-12
**Phase**: 1 (Design)

## Entity Relationship Diagram

```
┌─────────────────────────────────────────┐
│                  USER                    │
├─────────────────────────────────────────┤
│ PK  id: UUID                            │
│     email: VARCHAR(255) UNIQUE NOT NULL │
│     password_hash: VARCHAR(255) NOT NULL│
│     created_at: TIMESTAMP DEFAULT NOW() │
│     updated_at: TIMESTAMP DEFAULT NOW() │
└───────────────────┬─────────────────────┘
                    │ 1
                    │
                    │ owns
                    │
                    │ *
┌───────────────────┴─────────────────────┐
│                  TASK                    │
├─────────────────────────────────────────┤
│ PK  id: UUID                            │
│ FK  user_id: UUID NOT NULL              │
│     title: VARCHAR(200) NOT NULL        │
│     description: TEXT                   │
│     completed: BOOLEAN DEFAULT FALSE    │
│     created_at: TIMESTAMP DEFAULT NOW() │
│     updated_at: TIMESTAMP DEFAULT NOW() │
└─────────────────────────────────────────┘
```

## SQLModel Definitions

### User Model

```python
# backend/src/models/user.py
from datetime import datetime
from uuid import UUID, uuid4
from sqlmodel import Field, SQLModel, Relationship
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .task import Task

class UserBase(SQLModel):
    """Base user fields for shared validation."""
    email: str = Field(
        max_length=255,
        regex=r'^[\w\.-]+@[\w\.-]+\.\w+$',
        index=True,
        unique=True,
    )

class User(UserBase, table=True):
    """User database model."""
    __tablename__ = "users"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    password_hash: str = Field(max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship
    tasks: list["Task"] = Relationship(back_populates="user")

class UserCreate(UserBase):
    """Schema for user registration."""
    password: str = Field(min_length=8, max_length=128)
    confirm_password: str = Field(min_length=8, max_length=128)

class UserLogin(SQLModel):
    """Schema for user login."""
    email: str
    password: str

class UserRead(UserBase):
    """Schema for user response (no password)."""
    id: UUID
    created_at: datetime
```

### Task Model

```python
# backend/src/models/task.py
from datetime import datetime
from uuid import UUID, uuid4
from sqlmodel import Field, SQLModel, Relationship
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from .user import User

class TaskBase(SQLModel):
    """Base task fields for shared validation."""
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)

class Task(TaskBase, table=True):
    """Task database model."""
    __tablename__ = "tasks"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship
    user: "User" = Relationship(back_populates="tasks")

class TaskCreate(TaskBase):
    """Schema for task creation."""
    pass

class TaskUpdate(SQLModel):
    """Schema for task update (all fields optional)."""
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: Optional[bool] = None

class TaskRead(TaskBase):
    """Schema for task response."""
    id: UUID
    user_id: UUID
    completed: bool
    created_at: datetime
    updated_at: datetime
```

## Database Schema (SQL)

```sql
-- PostgreSQL schema for Neon

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);

CREATE TABLE tasks (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_tasks_user_id ON tasks(user_id);

-- Trigger to auto-update updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_users_updated_at
    BEFORE UPDATE ON users
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_tasks_updated_at
    BEFORE UPDATE ON tasks
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

## Validation Rules

### User Entity

| Field | Type | Constraints |
|-------|------|-------------|
| id | UUID | Auto-generated, primary key |
| email | String | Required, unique, valid email format, max 255 chars |
| password_hash | String | Required, never exposed in API responses |
| created_at | Timestamp | Auto-generated on insert |
| updated_at | Timestamp | Auto-updated on modification |

### Task Entity

| Field | Type | Constraints |
|-------|------|-------------|
| id | UUID | Auto-generated, primary key |
| user_id | UUID | Required, foreign key to users, indexed |
| title | String | Required, 1-200 characters |
| description | String | Optional, max 1000 characters |
| completed | Boolean | Default: false |
| created_at | Timestamp | Auto-generated on insert |
| updated_at | Timestamp | Auto-updated on modification |

## Data Access Patterns

### User Operations
- **Create**: Register new user (hash password)
- **Read**: Get user by email (for login)
- **Read**: Get user by ID (for auth)

### Task Operations
- **Create**: Add task for authenticated user
- **List**: Get all tasks for user (with optional filters)
- **Read**: Get single task (verify ownership)
- **Update**: Modify task (verify ownership)
- **Delete**: Remove task (verify ownership, cascade)

## Indexes

| Table | Index | Purpose |
|-------|-------|---------|
| users | idx_users_email | Fast email lookup for login |
| tasks | idx_tasks_user_id | Fast task listing by user |

## Cascade Rules

- When a user is deleted, all their tasks are deleted (CASCADE)
- Tasks cannot exist without a user (NOT NULL constraint)
