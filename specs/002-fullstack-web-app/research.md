# Research: Full-Stack Web Todo Application

**Feature**: 002-fullstack-web-app | **Date**: 2025-12-12
**Phase**: 0 (Research & Technical Decisions)

## Technical Decisions

### 1. Backend Framework: FastAPI

**Decision**: Use FastAPI as the backend framework.

**Rationale**:
- Native async support for database operations
- Automatic OpenAPI documentation generation
- Built-in Pydantic validation
- Excellent performance (Starlette + Pydantic)
- First-class dependency injection system

**Alternatives Considered**:
- Django REST Framework: More batteries-included but heavier
- Flask: Simpler but lacks async and auto-docs

### 2. ORM: SQLModel

**Decision**: Use SQLModel for database models.

**Rationale**:
- Combines SQLAlchemy with Pydantic
- Single model definition for DB and API schemas
- Native FastAPI integration
- Type hints throughout
- Relationships with `back_populates`

**Key Patterns** (from Context7 docs):
```python
from sqlmodel import Field, SQLModel, Relationship

class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    tasks: list["Task"] = Relationship(back_populates="user")

class Task(SQLModel, table=True):
    user_id: int = Field(foreign_key="user.id")
    user: User = Relationship(back_populates="tasks")
```

### 3. Database: Neon PostgreSQL

**Decision**: Use Neon serverless PostgreSQL.

**Rationale**:
- Serverless with automatic scaling
- Generous free tier (3GB storage, 1 compute)
- PostgreSQL compatibility
- Connection pooling built-in
- Branching for development

**Connection String Format**:
```
postgresql://user:password@ep-xxx.region.aws.neon.tech/dbname?sslmode=require
```

### 4. Authentication: JWT with passlib

**Decision**: Implement JWT authentication with passlib for password hashing.

**Rationale**:
- No external auth service dependencies
- Full control over auth flow
- Simpler than OAuth for Phase II scope
- python-jose for JWT encoding/decoding
- passlib[bcrypt] for password hashing

**Key Patterns** (from Context7 docs):
```python
from fastapi import Depends, Security
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token: str = Depends(oauth2_scheme)):
    # Decode and validate JWT
    pass
```

### 5. Frontend Framework: Next.js 15+

**Decision**: Use Next.js 15+ with App Router.

**Rationale**:
- React Server Components support
- File-based routing with App Router
- Built-in optimizations (images, fonts)
- Excellent TypeScript support
- Vercel deployment ready

**Key Patterns** (from Context7 docs):
```typescript
// Server Component (default)
async function Page() {
  const data = await fetch('...')
  return <div>{data}</div>
}

// Client Component
'use client'
function Interactive() {
  const [state, setState] = useState()
}
```

### 6. State Management: TanStack Query

**Decision**: Use TanStack Query for server state.

**Rationale**:
- Automatic caching and refetching
- Mutation support with optimistic updates
- Loading/error states built-in
- Devtools for debugging
- Works with any fetch mechanism

### 7. Form Handling: React Hook Form + Zod

**Decision**: Use React Hook Form with Zod validation.

**Rationale**:
- Uncontrolled inputs for performance
- Zod for type-safe schema validation
- Automatic TypeScript inference
- Small bundle size

### 8. Styling: Tailwind CSS

**Decision**: Use Tailwind CSS for styling.

**Rationale**:
- Utility-first approach
- No CSS-in-JS runtime
- Excellent responsive design utilities
- Dark mode support built-in
- Small production bundle (tree-shaking)

## API Design Decisions

### REST API Structure

```
/api/v1/
├── /auth
│   ├── POST /register     # Create account
│   ├── POST /login        # Get JWT token
│   └── POST /logout       # Invalidate token
└── /tasks
    ├── GET /              # List user's tasks
    ├── POST /             # Create task
    ├── GET /{id}          # Get task by ID
    ├── PUT /{id}          # Update task
    ├── PATCH /{id}        # Toggle completion
    └── DELETE /{id}       # Delete task
```

### Error Response Format

```json
{
  "detail": "Error message",
  "code": "ERROR_CODE",
  "field": "optional_field_name"
}
```

### JWT Token Structure

```json
{
  "sub": "user_id",
  "email": "user@example.com",
  "exp": 1234567890,
  "iat": 1234567800
}
```

## Security Considerations

1. **Password Hashing**: bcrypt with cost factor 12
2. **JWT Expiry**: 24 hours (configurable)
3. **CORS**: Whitelist frontend origin only
4. **SQL Injection**: Prevented by SQLModel/SQLAlchemy
5. **XSS**: React escapes by default
6. **HTTPS**: Required in production

## Development Environment

### Backend
- Python 3.13+
- UV for dependency management
- pytest for testing
- uvicorn for development server

### Frontend
- Node.js 20+
- npm/pnpm for packages
- Vitest for testing
- next dev for development

## Open Questions Resolved

| Question | Resolution |
|----------|------------|
| Email verification? | Not in Phase II scope |
| Password reset? | Not in Phase II scope |
| OAuth providers? | Not in Phase II scope |
| Rate limiting? | Basic implementation |
| Pagination? | Simple limit/offset |
