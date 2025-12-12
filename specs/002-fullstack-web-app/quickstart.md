# Quickstart Guide: Full-Stack Web Todo Application

**Feature**: 002-fullstack-web-app | **Date**: 2025-12-12

## Prerequisites

- Python 3.13+
- Node.js 20+
- UV (Python package manager)
- Neon PostgreSQL account (free tier)

## 1. Database Setup (Neon)

1. Create account at [neon.tech](https://neon.tech)
2. Create new project "todo-app"
3. Copy connection string:
   ```
   postgresql://user:pass@ep-xxx.region.aws.neon.tech/neondb?sslmode=require
   ```

## 2. Backend Setup

```bash
# Navigate to project root
cd 02_to_do_hackathon

# Create backend directory
mkdir -p backend/src/{models,schemas,services,api,utils}
mkdir -p backend/tests

# Initialize UV project
cd backend
uv init

# Add dependencies
uv add fastapi uvicorn sqlmodel asyncpg python-jose passlib[bcrypt] python-dotenv

# Add dev dependencies
uv add --dev pytest pytest-asyncio httpx
```

### Environment Variables

Create `backend/.env`:
```env
# Database
DATABASE_URL=postgresql+asyncpg://user:pass@ep-xxx.region.aws.neon.tech/neondb?sslmode=require

# JWT Settings
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# CORS
FRONTEND_URL=http://localhost:3000
```

### Run Backend

```bash
cd backend
uv run uvicorn src.main:app --reload --port 8000
```

API available at: http://localhost:8000
Docs at: http://localhost:8000/docs

## 3. Frontend Setup

```bash
# Navigate to project root
cd 02_to_do_hackathon

# Create Next.js app
npx create-next-app@latest frontend --typescript --tailwind --eslint --app --src-dir --import-alias "@/*"

cd frontend

# Add dependencies
npm install @tanstack/react-query axios zod react-hook-form @hookform/resolvers
```

### Environment Variables

Create `frontend/.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### Run Frontend

```bash
cd frontend
npm run dev
```

App available at: http://localhost:3000

## 4. Project Structure

```
02_to_do_hackathon/
├── backend/
│   ├── src/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── api/
│   │   └── utils/
│   ├── tests/
│   ├── pyproject.toml
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   ├── lib/
│   │   ├── hooks/
│   │   └── types/
│   ├── package.json
│   └── .env.local
└── specs/
    └── 002-fullstack-web-app/
```

## 5. Development Workflow

### Start Both Servers

Terminal 1 (Backend):
```bash
cd backend && uv run uvicorn src.main:app --reload
```

Terminal 2 (Frontend):
```bash
cd frontend && npm run dev
```

### Run Tests

Backend:
```bash
cd backend && uv run pytest -v
```

Frontend:
```bash
cd frontend && npm test
```

## 6. API Testing

### Register User
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "password123", "confirm_password": "password123"}'
```

### Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "password123"}'
```

### Create Task (with token)
```bash
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{"title": "Test task", "description": "My first task"}'
```

## 7. Common Issues

### CORS Errors
Ensure `FRONTEND_URL` in backend `.env` matches your frontend URL.

### Database Connection
- Verify Neon connection string includes `?sslmode=require`
- Check if IP is whitelisted in Neon dashboard

### JWT Token Expired
Default expiry is 24 hours. For development, you can increase `ACCESS_TOKEN_EXPIRE_MINUTES`.

## 8. Next Steps

1. Complete backend implementation (models, routes, services)
2. Complete frontend pages (login, register, dashboard)
3. Add authentication flow
4. Implement task CRUD operations
5. Add error handling and loading states
6. Run full test suite
