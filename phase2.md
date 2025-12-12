# Phase II: Full-Stack Web Todo Application

**Status**: Complete ✅ | **Backend Tests**: 26 passing | **Frontend Build**: Success

## Overview

A full-stack web todo application with user authentication. Backend uses FastAPI with SQLModel ORM. Frontend uses Next.js 15+ with TypeScript and Tailwind CSS.

## Features

- User registration and login (JWT authentication)
- Create, view, update, and delete tasks
- Toggle task completion status
- Data persistence with PostgreSQL
- Responsive web interface
- Data isolation per user

## Prerequisites

- Python 3.13+
- Node.js 20+
- [UV](https://docs.astral.sh/uv/) package manager
- PostgreSQL database (Neon recommended for serverless)

## Quick Start

### 1. Clone and Install Dependencies

```bash
# Navigate to project root
cd 02_to_do_hackathon

# Install Python dependencies
uv sync

# Install Node.js dependencies
cd frontend && npm install && cd ..
```

### 2. Configure Environment

**Backend** (`backend/.env`):
```env
# Database (Neon PostgreSQL or local)
DATABASE_URL=postgresql+asyncpg://user:password@host/dbname?sslmode=require

# For local testing with SQLite:
# DATABASE_URL=sqlite+aiosqlite:///./test.db

# JWT Settings
SECRET_KEY=your-super-secret-key-min-32-characters
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# CORS
FRONTEND_URL=http://localhost:3000
```

**Frontend** (`frontend/.env.local`):
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### 3. Run the Application

**Terminal 1 - Backend:**
```bash
cd backend
uv run uvicorn src.main:app --reload --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### 4. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## Usage

### User Flow

1. **Register**: Go to `/register`, create account with email and password
2. **Login**: Go to `/login`, sign in with credentials
3. **Dashboard**: Manage your tasks at `/dashboard`
4. **Logout**: Click "Sign Out" in the header

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/register` | Register new user |
| POST | `/api/v1/auth/login` | Login (returns JWT) |
| POST | `/api/v1/auth/logout` | Logout |
| GET | `/api/v1/auth/me` | Get current user |
| GET | `/api/v1/tasks` | List user's tasks |
| POST | `/api/v1/tasks` | Create task |
| GET | `/api/v1/tasks/{id}` | Get task by ID |
| PUT | `/api/v1/tasks/{id}` | Update task |
| PATCH | `/api/v1/tasks/{id}` | Partial update (toggle) |
| DELETE | `/api/v1/tasks/{id}` | Delete task |

### Example API Calls

```bash
# Register
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "password123", "confirm_password": "password123"}'

# Login
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=password123"

# Create Task (with token)
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your_token>" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'

# List Tasks
curl http://localhost:8000/api/v1/tasks \
  -H "Authorization: Bearer <your_token>"
```

## Running Tests

### Backend Tests

```bash
cd backend
uv run pytest -v
```

**Results:**
```
============================= test session starts ==============================
collected 26 items

tests/test_auth.py::test_register_success PASSED
tests/test_auth.py::test_register_passwords_mismatch PASSED
tests/test_auth.py::test_register_duplicate_email PASSED
...
tests/test_tasks.py::test_task_data_isolation PASSED

======================= 26 passed in 9.44s =======================
```

### Frontend Build

```bash
cd frontend
npm run build
```

**Results:**
```
Route (app)
┌ ○ /
├ ○ /_not-found
├ ○ /dashboard
├ ○ /login
└ ○ /register

○  (Static)  prerendered as static content
```

## Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           Frontend (Next.js)                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
│  │   Pages     │  │  Components │  │    Hooks    │  │  API Client │    │
│  │  (App Dir)  │  │  (React)    │  │ (TanStack)  │  │  (axios)    │    │
│  └─────────────┘  └─────────────┘  └─────────────┘  └──────┬──────┘    │
└────────────────────────────────────────────────────────────┼────────────┘
                                                             │ HTTP/REST
                                                             ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                          Backend (FastAPI)                               │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
│  │ API Routes  │→ │  Services   │→ │   Models    │→ │  Database   │    │
│  │  (api/)     │  │ (services/) │  │ (SQLModel)  │  │   (Neon)    │    │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘    │
└─────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                        PostgreSQL Database                               │
└─────────────────────────────────────────────────────────────────────────┘
```

## Project Structure

```
02_to_do_hackathon/
├── backend/
│   ├── src/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app entry
│   │   ├── config.py            # Environment config
│   │   ├── database.py          # DB connection
│   │   ├── models/
│   │   │   ├── user.py          # User SQLModel
│   │   │   └── task.py          # Task SQLModel
│   │   ├── schemas/
│   │   │   ├── user.py          # User Pydantic schemas
│   │   │   └── task.py          # Task Pydantic schemas
│   │   ├── services/
│   │   │   ├── auth.py          # Auth business logic
│   │   │   └── task.py          # Task business logic
│   │   ├── api/
│   │   │   ├── deps.py          # Dependencies
│   │   │   ├── auth.py          # Auth routes
│   │   │   └── tasks.py         # Task routes
│   │   └── utils/
│   │       └── security.py      # JWT & password utils
│   ├── tests/
│   │   ├── conftest.py          # Test fixtures
│   │   ├── test_auth.py         # Auth tests (12)
│   │   └── test_tasks.py        # Task tests (14)
│   ├── pyproject.toml
│   ├── pytest.ini
│   ├── .env.example
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── layout.tsx       # Root layout
│   │   │   ├── page.tsx         # Landing page
│   │   │   ├── login/page.tsx   # Login page
│   │   │   ├── register/page.tsx # Register page
│   │   │   └── dashboard/
│   │   │       ├── layout.tsx   # Protected layout
│   │   │       └── page.tsx     # Task dashboard
│   │   ├── components/
│   │   │   ├── providers.tsx    # Query + Auth providers
│   │   │   ├── ui/              # Button, Input, Card, Loading
│   │   │   ├── auth/            # LoginForm, RegisterForm
│   │   │   └── tasks/           # TaskForm, TaskItem, TaskList
│   │   ├── hooks/
│   │   │   ├── use-auth.tsx     # Auth context & hook
│   │   │   └── use-tasks.ts     # Task queries & mutations
│   │   ├── lib/
│   │   │   ├── api.ts           # Axios instance
│   │   │   ├── auth.ts          # Token utilities
│   │   │   └── utils.ts         # Helper functions
│   │   └── types/
│   │       └── index.ts         # TypeScript interfaces
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   ├── .env.local.example
│   └── .env.local
│
└── specs/
    └── 002-fullstack-web-app/
        ├── spec.md              # Feature specification
        ├── plan.md              # Implementation plan
        ├── tasks.md             # Task breakdown (102 tasks)
        ├── research.md          # Technical decisions
        ├── data-model.md        # Entity definitions
        ├── quickstart.md        # Setup guide
        └── contracts/
            └── api-contract.md  # REST API contract
```

## Technology Stack

### Backend
| Technology | Purpose |
|------------|---------|
| FastAPI | Web framework |
| SQLModel | ORM (SQLAlchemy + Pydantic) |
| PostgreSQL | Database (Neon serverless) |
| python-jose | JWT tokens |
| passlib + bcrypt | Password hashing |
| pytest | Testing |

### Frontend
| Technology | Purpose |
|------------|---------|
| Next.js 15 | React framework (App Router) |
| TypeScript | Type safety |
| Tailwind CSS | Styling |
| TanStack Query | Server state management |
| React Hook Form | Form handling |
| Zod | Schema validation |
| Axios | HTTP client |

## Database Schema

### Users Table
| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID | PRIMARY KEY |
| email | VARCHAR(255) | UNIQUE, NOT NULL |
| password_hash | VARCHAR(255) | NOT NULL |
| created_at | TIMESTAMP | DEFAULT NOW() |
| updated_at | TIMESTAMP | DEFAULT NOW() |

### Tasks Table
| Column | Type | Constraints |
|--------|------|-------------|
| id | UUID | PRIMARY KEY |
| user_id | UUID | FOREIGN KEY → users.id |
| title | VARCHAR(200) | NOT NULL |
| description | TEXT | NULLABLE |
| completed | BOOLEAN | DEFAULT FALSE |
| created_at | TIMESTAMP | DEFAULT NOW() |
| updated_at | TIMESTAMP | DEFAULT NOW() |

## Security

- Passwords hashed with bcrypt
- JWT tokens for authentication (24h expiry)
- CORS configured for frontend origin
- User data isolation (users can only access their own tasks)
- Input validation on all endpoints

## Common Issues

### CORS Errors
Ensure `FRONTEND_URL` in backend `.env` matches your frontend URL.

### Database Connection
- Verify connection string includes `?sslmode=require` for Neon
- Check if IP is whitelisted in database dashboard

### JWT Token Expired
Default expiry is 24 hours. Adjust `ACCESS_TOKEN_EXPIRE_MINUTES` if needed.

## Previous Phase

See [phase1.md](./phase1.md) for the console application.

## Next Phase

Phase III will add AI-powered features with OpenAI integration.
