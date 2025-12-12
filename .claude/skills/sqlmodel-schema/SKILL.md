---
name: sqlmodel-schema
description: "Generate SQLModel database models, relationships, and Neon PostgreSQL configurations. Includes migration patterns and query helpers. Use when defining database schemas."
allowed-tools:
  - Read
  - Write
  - Edit
---

# SQLModel Schema Skill

## What This Does
Provides templates for SQLModel database models with proper typing, relationships, and Neon PostgreSQL configuration.

## When to Use This
- Defining new database models
- Setting up relationships between tables
- Configuring database connections
- Creating CRUD operations

## Templates

### Base Model Pattern
```python
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class TimestampMixin(SQLModel):
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class BaseModel(TimestampMixin):
    id: Optional[int] = Field(default=None, primary_key=True)
```

### Task Model (Example)
```python
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, List

class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True, foreign_key="users.id")
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False, index=True)
    priority: str = Field(default="medium")  # low, medium, high
    due_date: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    user: Optional["User"] = Relationship(back_populates="tasks")
    tags: List["Tag"] = Relationship(back_populates="tasks", link_model=TaskTag)
```

### Neon PostgreSQL Connection
```python
from sqlmodel import SQLModel, create_engine, Session
import os

# Neon connection string format
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://user:password@ep-xxx.region.aws.neon.tech/dbname?sslmode=require"
)

# Create engine with connection pooling
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Set to False in production
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
)

def init_db():
    """Create all tables."""
    SQLModel.metadata.create_all(engine)

def get_session():
    """Dependency for FastAPI routes."""
    with Session(engine) as session:
        yield session
```

### CRUD Operations Pattern
```python
from sqlmodel import Session, select
from typing import Optional, List, TypeVar, Generic, Type
from models.base import BaseModel

T = TypeVar("T", bound=BaseModel)

class CRUDBase(Generic[T]):
    def __init__(self, model: Type[T]):
        self.model = model

    def get(self, session: Session, id: int) -> Optional[T]:
        return session.get(self.model, id)

    def get_multi(
        self,
        session: Session,
        skip: int = 0,
        limit: int = 100
    ) -> List[T]:
        statement = select(self.model).offset(skip).limit(limit)
        return session.exec(statement).all()

    def create(self, session: Session, obj_in: dict) -> T:
        db_obj = self.model(**obj_in)
        session.add(db_obj)
        session.commit()
        session.refresh(db_obj)
        return db_obj

    def update(self, session: Session, db_obj: T, obj_in: dict) -> T:
        for key, value in obj_in.items():
            if value is not None:
                setattr(db_obj, key, value)
        session.add(db_obj)
        session.commit()
        session.refresh(db_obj)
        return db_obj

    def delete(self, session: Session, id: int) -> bool:
        obj = session.get(self.model, id)
        if obj:
            session.delete(obj)
            session.commit()
            return True
        return False
```

### Relationship Patterns

#### One-to-Many
```python
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tasks: List["Task"] = Relationship(back_populates="user")

class Task(SQLModel, table=True):
    user_id: int = Field(foreign_key="user.id")
    user: Optional[User] = Relationship(back_populates="tasks")
```

#### Many-to-Many (with link table)
```python
class TaskTag(SQLModel, table=True):
    task_id: int = Field(foreign_key="task.id", primary_key=True)
    tag_id: int = Field(foreign_key="tag.id", primary_key=True)

class Task(SQLModel, table=True):
    tags: List["Tag"] = Relationship(back_populates="tasks", link_model=TaskTag)

class Tag(SQLModel, table=True):
    tasks: List["Task"] = Relationship(back_populates="tags", link_model=TaskTag)
```

## Conventions
- Use `table=True` for database tables
- Use `Optional[int]` with `default=None` for primary keys
- Add indexes for frequently queried columns
- Use Field constraints for validation
- Separate Pydantic schemas from SQLModel tables
