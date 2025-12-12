# Implementation Plan: Full-Stack Web Todo Application

**Branch**: `002-fullstack-web-app` | **Date**: 2025-12-12 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-fullstack-web-app/spec.md`
**Phase**: II (Hackathon II - Evolution of Todo)

## Summary

Build a full-stack web todo application with user authentication. The backend uses FastAPI with SQLModel ORM connecting to Neon PostgreSQL. The frontend uses Next.js 15+ with App Router, TypeScript, and Tailwind CSS. Users can register, login, and perform CRUD operations on their personal tasks with data persistence.

## Technical Context

**Language/Version**: Python 3.13+ (Backend), TypeScript 5+ (Frontend)
**Primary Dependencies**:
- Backend: FastAPI, SQLModel, python-jose, passlib, asyncpg
- Frontend: Next.js 15+, React 19, TanStack Query, React Hook Form, Zod, Tailwind CSS
**Storage**: Neon PostgreSQL (serverless)
**Testing**: pytest (Backend), Jest/Vitest (Frontend)
**Target Platform**: Web browsers (Chrome, Firefox, Safari, Edge)
**Project Type**: Web application (backend + frontend)
**Performance Goals**: API <500ms p95, Frontend Lighthouse >80
**Constraints**: JWT auth, data isolation per user, responsive design
**Scale/Scope**: 100 concurrent users, ~10 screens

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-Driven Development | PASS | Specification created via `/sp.specify` |
| II. Iterative Evolution | PASS | Phase II builds on Phase I foundation |
| III. Clean Architecture | PASS | Separate backend/frontend, layered architecture |
| IV. Test-First Validation | PASS | pytest + Jest tests planned |
| V. Reusable Intelligence | PASS | Using existing subagents and skills |
| VI. Cloud-Native Ready | PASS | Neon PostgreSQL, env-var config, stateless API |

**Gate Result**: ALL PASS - Proceed to Phase 0

## Project Structure

### Documentation (this feature)

```text
specs/002-fullstack-web-app/
├── spec.md              # Feature specification (completed)
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── api-contract.md  # REST API contract
├── checklists/
│   └── requirements.md  # Quality checklist (completed)
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── config.py            # Environment configuration
│   ├── database.py          # Database connection & session
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py          # User SQLModel
│   │   └── task.py          # Task SQLModel
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py          # User Pydantic schemas
│   │   └── task.py          # Task Pydantic schemas
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication service
│   │   └── task.py          # Task service
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py          # Dependencies (get_current_user)
│   │   ├── auth.py          # Auth routes (/register, /login, /logout)
│   │   └── tasks.py         # Task routes (CRUD)
│   └── utils/
│       ├── __init__.py
│       └── security.py      # Password hashing, JWT utils
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # pytest fixtures
│   ├── test_auth.py         # Auth endpoint tests
│   └── test_tasks.py        # Task endpoint tests
├── pyproject.toml           # UV project config
└── .env.example             # Environment template

frontend/
├── src/
│   ├── app/
│   │   ├── layout.tsx       # Root layout
│   │   ├── page.tsx         # Home/landing page
│   │   ├── login/
│   │   │   └── page.tsx     # Login page
│   │   ├── register/
│   │   │   └── page.tsx     # Registration page
│   │   └── dashboard/
│   │       ├── layout.tsx   # Protected layout
│   │       └── page.tsx     # Task dashboard
│   ├── components/
│   │   ├── ui/              # Reusable UI components
│   │   ├── auth/            # Auth forms
│   │   └── tasks/           # Task components
│   ├── lib/
│   │   ├── api.ts           # API client
│   │   ├── auth.ts          # Auth utilities
│   │   └── utils.ts         # Utilities
│   ├── hooks/
│   │   ├── use-auth.ts      # Auth hook
│   │   └── use-tasks.ts     # Tasks hook
│   └── types/
│       └── index.ts         # TypeScript types
├── public/
├── package.json
├── tsconfig.json
├── tailwind.config.ts
└── next.config.ts
```

**Structure Decision**: Web application structure selected. Backend (FastAPI) and Frontend (Next.js) are separate projects with clear API contract. This enables independent deployment and scaling in future phases.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           Frontend (Next.js)                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
│  │   Pages     │  │  Components │  │    Hooks    │  │  API Client │    │
│  │  (App Dir)  │  │  (React)    │  │ (TanStack)  │  │  (fetch)    │    │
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
│         ↓                                                               │
│  ┌─────────────┐  ┌─────────────┐                                      │
│  │    Auth     │  │  Schemas    │                                      │
│  │   (JWT)     │  │ (Pydantic)  │                                      │
│  └─────────────┘  └─────────────┘                                      │
└─────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                        Neon PostgreSQL                                   │
│                    (Serverless Database)                                 │
└─────────────────────────────────────────────────────────────────────────┘
```

## Dependency Flow

### Backend
- **API Routes** → **Services** → **Models** → **Database**
- **API Routes** → **Auth (JWT)** → **Services**
- **Schemas** used for request/response validation

### Frontend
- **Pages** → **Components** → **Hooks** → **API Client** → **Backend**
- **Auth Context** provides user state across components

## Technology Decisions

| Decision | Choice | Alternatives Considered | Rationale |
|----------|--------|------------------------|-----------|
| Backend Framework | FastAPI | Django, Flask | Async, automatic OpenAPI docs, Pydantic validation |
| ORM | SQLModel | SQLAlchemy, Tortoise | Pydantic + SQLAlchemy hybrid, FastAPI native |
| Database | Neon PostgreSQL | Supabase, PlanetScale | Serverless, generous free tier, PostgreSQL |
| Auth | JWT + passlib | Better Auth, Auth.js | Simple, no external deps, full control |
| Frontend Framework | Next.js 15 | Vite + React, Remix | App Router, RSC support, Vercel integration |
| Styling | Tailwind CSS | CSS Modules, styled-components | Utility-first, fast development |
| State Management | TanStack Query | Redux, Zustand | Server state caching, mutations |
| Forms | React Hook Form + Zod | Formik, native forms | Type-safe validation, performance |

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Neon cold starts | Medium | Low | Connection pooling, keep-alive |
| JWT token security | Medium | High | Short expiry, refresh tokens, HTTPS |
| CORS issues | High | Medium | Proper CORS config, proxy in dev |
| API versioning | Low | Medium | Version prefix from start (/api/v1) |

## Complexity Tracking

> No violations - dual project structure appropriate for full-stack web app

| Principle | Decision | Rationale |
|-----------|----------|-----------|
| Two projects | Yes | Backend/frontend separation standard for web apps |
| External database | Yes | Persistence required per Phase II spec |
| JWT auth | Yes | Simpler than OAuth for Phase II scope |

## Next Steps

1. **Phase 0**: Create `research.md` (technical decisions documented above)
2. **Phase 1**: Create `data-model.md`, `contracts/api-contract.md`, `quickstart.md`
3. **Phase 2**: Run `/sp.tasks` to generate task breakdown
4. **Implementation**: Run `/sp.implement` to execute tasks
