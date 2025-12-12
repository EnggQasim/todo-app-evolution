# Tasks: Full-Stack Web Todo Application

**Input**: Design documents from `/specs/002-fullstack-web-app/`
**Prerequisites**: plan.md ✓, spec.md ✓, research.md ✓, data-model.md ✓, contracts/api-contract.md ✓

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to
- **[BE]**: Backend task
- **[FE]**: Frontend task

---

## Phase 1: Backend Setup (6 tasks)

**Purpose**: Initialize FastAPI backend project structure

- [ ] T001 [BE] Create backend directory structure per plan.md
- [ ] T002 [BE] Initialize UV project with pyproject.toml
- [ ] T003 [P] [BE] Add FastAPI dependencies (fastapi, uvicorn, sqlmodel, asyncpg, python-jose, passlib)
- [ ] T004 [P] [BE] Add dev dependencies (pytest, pytest-asyncio, httpx)
- [ ] T005 [P] [BE] Create .env.example with required environment variables
- [ ] T006 [BE] Create backend/src/__init__.py package marker

**Checkpoint**: Backend project initialized, dependencies installed

---

## Phase 2: Frontend Setup (6 tasks)

**Purpose**: Initialize Next.js frontend project structure

- [ ] T007 [FE] Create Next.js 15 app with TypeScript and Tailwind CSS
- [ ] T008 [P] [FE] Add dependencies (tanstack-query, axios, zod, react-hook-form)
- [ ] T009 [P] [FE] Configure TypeScript strict mode in tsconfig.json
- [ ] T010 [P] [FE] Create .env.local.example with NEXT_PUBLIC_API_URL
- [ ] T011 [P] [FE] Create src/types/index.ts with User and Task TypeScript interfaces
- [ ] T012 [FE] Create src/lib/api.ts with axios instance and base configuration

**Checkpoint**: Frontend project initialized, dependencies installed

---

## Phase 3: Backend Foundational (10 tasks)

**Purpose**: Core infrastructure that blocks all user story implementation

**⚠️ CRITICAL**: No API routes can be implemented until this phase is complete

- [ ] T013 [BE] Create backend/src/config.py with Settings class (env vars)
- [ ] T014 [BE] Create backend/src/database.py with async engine and session
- [ ] T015 [P] [BE] Create backend/src/models/__init__.py
- [ ] T016 [BE] Create backend/src/models/user.py with User SQLModel
- [ ] T017 [BE] Create backend/src/models/task.py with Task SQLModel
- [ ] T018 [P] [BE] Create backend/src/schemas/__init__.py
- [ ] T019 [P] [BE] Create backend/src/schemas/user.py (UserCreate, UserLogin, UserRead)
- [ ] T020 [P] [BE] Create backend/src/schemas/task.py (TaskCreate, TaskUpdate, TaskRead)
- [ ] T021 [BE] Create backend/src/utils/security.py (password hashing, JWT utils)
- [ ] T022 [BE] Create backend/src/main.py with FastAPI app, CORS, startup event

**Checkpoint**: Database models ready, security utilities ready, app skeleton running

---

## Phase 4: Frontend Foundational (8 tasks)

**Purpose**: Core frontend infrastructure for auth and API integration

- [ ] T023 [FE] Create src/lib/auth.ts with token storage utilities
- [ ] T024 [FE] Create src/hooks/use-auth.ts with auth context and provider
- [ ] T025 [FE] Create src/app/layout.tsx with QueryClientProvider and AuthProvider
- [ ] T026 [P] [FE] Create src/components/ui/button.tsx
- [ ] T027 [P] [FE] Create src/components/ui/input.tsx
- [ ] T028 [P] [FE] Create src/components/ui/card.tsx
- [ ] T029 [P] [FE] Create src/components/ui/loading.tsx (spinner component)
- [ ] T030 [FE] Create src/app/page.tsx (landing page with links to login/register)

**Checkpoint**: UI components ready, auth context ready

---

## Phase 5: User Story 1 - User Registration (Priority: P1) 🎯 MVP

**Goal**: Users can create new accounts with email and password

**Independent Test**: Navigate to /register, fill form, submit, verify account created

### Backend Implementation

- [ ] T031 [BE] [US1] Create backend/src/services/__init__.py
- [ ] T032 [BE] [US1] Create backend/src/services/auth.py with register_user function
- [ ] T033 [BE] [US1] Create backend/src/api/__init__.py
- [ ] T034 [BE] [US1] Create backend/src/api/auth.py with POST /auth/register endpoint
- [ ] T035 [BE] [US1] Add email uniqueness check and appropriate error response

### Frontend Implementation

- [ ] T036 [FE] [US1] Create src/components/auth/register-form.tsx with React Hook Form + Zod
- [ ] T037 [FE] [US1] Create src/app/register/page.tsx
- [ ] T038 [FE] [US1] Add form validation (email format, password match, min length)
- [ ] T039 [FE] [US1] Add error display for duplicate email

### Tests

- [ ] T040 [P] [BE] [US1] Create backend/tests/__init__.py and conftest.py
- [ ] T041 [BE] [US1] Create backend/tests/test_auth.py with registration tests

**Checkpoint**: Users can register new accounts

---

## Phase 6: User Story 2 - User Login (Priority: P1) 🎯 MVP

**Goal**: Registered users can log in and receive JWT token

**Independent Test**: Navigate to /login, enter credentials, verify redirected to dashboard

### Backend Implementation

- [ ] T042 [BE] [US2] Add login_user function to backend/src/services/auth.py
- [ ] T043 [BE] [US2] Add POST /auth/login endpoint to backend/src/api/auth.py
- [ ] T044 [BE] [US2] Create backend/src/api/deps.py with get_current_user dependency
- [ ] T045 [BE] [US2] Add GET /auth/me endpoint to verify token

### Frontend Implementation

- [ ] T046 [FE] [US2] Create src/components/auth/login-form.tsx
- [ ] T047 [FE] [US2] Create src/app/login/page.tsx
- [ ] T048 [FE] [US2] Update use-auth.ts with login mutation and token storage
- [ ] T049 [FE] [US2] Add redirect to dashboard on successful login

### Tests

- [ ] T050 [BE] [US2] Add login tests to backend/tests/test_auth.py

**Checkpoint**: Users can log in and receive authentication token

---

## Phase 7: User Story 3 - User Logout (Priority: P1) 🎯 MVP

**Goal**: Logged-in users can log out securely

**Independent Test**: Click logout, verify redirected to login, verify cannot access dashboard

### Backend Implementation

- [ ] T051 [BE] [US3] Add POST /auth/logout endpoint (optional - client-side sufficient)

### Frontend Implementation

- [ ] T052 [FE] [US3] Add logout function to use-auth.ts (clear token, reset state)
- [ ] T053 [FE] [US3] Create src/app/dashboard/layout.tsx with protected route wrapper
- [ ] T054 [FE] [US3] Add logout button to dashboard layout
- [ ] T055 [FE] [US3] Implement redirect to login when not authenticated

**Checkpoint**: Users can log out and protected routes are secured

---

## Phase 8: User Story 4 - Create Task (Priority: P1) 🎯 MVP

**Goal**: Authenticated users can create new tasks

**Independent Test**: Log in, click Add Task, enter title, verify task appears

### Backend Implementation

- [ ] T056 [BE] [US4] Create backend/src/services/task.py with create_task function
- [ ] T057 [BE] [US4] Create backend/src/api/tasks.py with POST /tasks endpoint
- [ ] T058 [BE] [US4] Add input validation for title (required, max 200 chars)

### Frontend Implementation

- [ ] T059 [FE] [US4] Create src/components/tasks/task-form.tsx
- [ ] T060 [FE] [US4] Create src/hooks/use-tasks.ts with TanStack Query mutations
- [ ] T061 [FE] [US4] Add create task form to dashboard page
- [ ] T062 [FE] [US4] Add optimistic update for task creation

### Tests

- [ ] T063 [BE] [US4] Create backend/tests/test_tasks.py with create task tests

**Checkpoint**: Users can create new tasks

---

## Phase 9: User Story 5 - View Tasks (Priority: P1) 🎯 MVP

**Goal**: Authenticated users can see their task list

**Independent Test**: Log in, verify all user's tasks displayed with status

### Backend Implementation

- [ ] T064 [BE] [US5] Add get_user_tasks function to backend/src/services/task.py
- [ ] T065 [BE] [US5] Add GET /tasks endpoint to backend/src/api/tasks.py
- [ ] T066 [BE] [US5] Ensure user can only see their own tasks (data isolation)

### Frontend Implementation

- [ ] T067 [FE] [US5] Create src/components/tasks/task-list.tsx
- [ ] T068 [FE] [US5] Create src/components/tasks/task-item.tsx
- [ ] T069 [FE] [US5] Create src/app/dashboard/page.tsx with task list
- [ ] T070 [FE] [US5] Add empty state message when no tasks
- [ ] T071 [FE] [US5] Add loading state while fetching tasks

### Tests

- [ ] T072 [BE] [US5] Add list tasks tests to backend/tests/test_tasks.py

**Checkpoint**: Users can view their task list with completion status

---

## Phase 10: User Story 6 - Update Task (Priority: P2)

**Goal**: Users can edit task title and description

**Independent Test**: Select task, edit title, save, verify changes persisted

### Backend Implementation

- [ ] T073 [BE] [US6] Add update_task function to backend/src/services/task.py
- [ ] T074 [BE] [US6] Add PUT /tasks/{id} endpoint to backend/src/api/tasks.py
- [ ] T075 [BE] [US6] Add ownership check (403 if not owner)

### Frontend Implementation

- [ ] T076 [FE] [US6] Create src/components/tasks/edit-task-modal.tsx
- [ ] T077 [FE] [US6] Add edit button to task-item.tsx
- [ ] T078 [FE] [US6] Add update mutation to use-tasks.ts
- [ ] T079 [FE] [US6] Add cancel edit functionality

### Tests

- [ ] T080 [BE] [US6] Add update task tests to backend/tests/test_tasks.py

**Checkpoint**: Users can edit their tasks

---

## Phase 11: User Story 7 - Toggle Task Completion (Priority: P2)

**Goal**: Users can mark tasks complete/incomplete

**Independent Test**: Click checkbox on task, verify status toggles and persists

### Backend Implementation

- [ ] T081 [BE] [US7] Add PATCH /tasks/{id} endpoint for partial updates
- [ ] T082 [BE] [US7] Implement toggle_completion in task service

### Frontend Implementation

- [ ] T083 [FE] [US7] Add checkbox to task-item.tsx for completion toggle
- [ ] T084 [FE] [US7] Add toggle mutation to use-tasks.ts
- [ ] T085 [FE] [US7] Add visual indicator for completed tasks (strikethrough)
- [ ] T086 [FE] [US7] Add optimistic update for toggle

### Tests

- [ ] T087 [BE] [US7] Add toggle completion tests to backend/tests/test_tasks.py

**Checkpoint**: Users can toggle task completion status

---

## Phase 12: User Story 8 - Delete Task (Priority: P3)

**Goal**: Users can delete tasks with confirmation

**Independent Test**: Click delete on task, confirm, verify task removed

### Backend Implementation

- [ ] T088 [BE] [US8] Add delete_task function to backend/src/services/task.py
- [ ] T089 [BE] [US8] Add DELETE /tasks/{id} endpoint to backend/src/api/tasks.py

### Frontend Implementation

- [ ] T090 [FE] [US8] Create src/components/ui/confirm-dialog.tsx
- [ ] T091 [FE] [US8] Add delete button to task-item.tsx
- [ ] T092 [FE] [US8] Add delete mutation to use-tasks.ts with confirmation
- [ ] T093 [FE] [US8] Add optimistic update for deletion

### Tests

- [ ] T094 [BE] [US8] Add delete task tests to backend/tests/test_tasks.py

**Checkpoint**: Users can delete tasks with confirmation

---

## Phase 13: Polish & Integration (8 tasks)

**Purpose**: Final polish, error handling, and cross-cutting concerns

- [ ] T095 [P] [BE] Add comprehensive error handling middleware
- [ ] T096 [P] [BE] Add request logging
- [ ] T097 [P] [FE] Add global error boundary component
- [ ] T098 [P] [FE] Add toast notifications for success/error feedback
- [ ] T099 [FE] Implement responsive design for mobile
- [ ] T100 [FE] Add keyboard navigation for accessibility
- [ ] T101 Run full backend test suite and verify all pass
- [ ] T102 Run frontend build and verify no errors

**Checkpoint**: Application polished and production-ready

---

## Summary

| Phase | Tasks | Purpose |
|-------|-------|---------|
| 1. Backend Setup | 6 | Initialize FastAPI project |
| 2. Frontend Setup | 6 | Initialize Next.js project |
| 3. Backend Foundation | 10 | Models, security, database |
| 4. Frontend Foundation | 8 | UI components, auth context |
| 5. US1 Registration | 11 | User registration |
| 6. US2 Login | 9 | User login |
| 7. US3 Logout | 5 | User logout |
| 8. US4 Create Task | 8 | Create tasks |
| 9. US5 View Tasks | 9 | View task list |
| 10. US6 Update Task | 8 | Edit tasks |
| 11. US7 Toggle | 7 | Mark complete/incomplete |
| 12. US8 Delete | 7 | Delete tasks |
| 13. Polish | 8 | Final polish |
| **Total** | **102** | |

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Backend Setup)     →  Phase 3 (Backend Foundation)
Phase 2 (Frontend Setup)    →  Phase 4 (Frontend Foundation)
Phase 3 + 4                 →  Phases 5-12 (User Stories)
Phases 5-12                 →  Phase 13 (Polish)
```

### MVP Path (Minimum Viable Product)

1. Phase 1: Backend Setup
2. Phase 2: Frontend Setup (parallel with Phase 1)
3. Phase 3: Backend Foundation
4. Phase 4: Frontend Foundation (can overlap with Phase 3)
5. Phase 5: US1 Registration
6. Phase 6: US2 Login
7. Phase 7: US3 Logout
8. Phase 8: US4 Create Task
9. Phase 9: US5 View Tasks

**MVP Complete**: Users can register, login, create tasks, view tasks, logout

### Parallel Opportunities

- Phases 1 & 2: Can run in parallel (different projects)
- Tasks marked [P]: Can run in parallel within phase
- Backend & Frontend tasks within user story: Can run in parallel

---

## Implementation Notes

- Use `uv run` for all Python commands
- Use `npm run` for all Node.js commands
- Test each user story independently before moving to next
- Commit after each task or logical group
