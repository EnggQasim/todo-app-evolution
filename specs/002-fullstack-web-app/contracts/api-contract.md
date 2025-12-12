# API Contract: Full-Stack Web Todo Application

**Feature**: 002-fullstack-web-app | **Date**: 2025-12-12
**Base URL**: `http://localhost:8000/api/v1`

## Authentication

All task endpoints require JWT authentication via Bearer token.

```
Authorization: Bearer <jwt_token>
```

## Endpoints

### Authentication

#### POST /auth/register

Create a new user account.

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securepass123",
  "confirm_password": "securepass123"
}
```

**Response 201 Created**:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "created_at": "2025-12-12T10:30:00Z"
}
```

**Response 400 Bad Request** (validation error):
```json
{
  "detail": "Passwords do not match",
  "code": "PASSWORDS_MISMATCH"
}
```

**Response 409 Conflict** (email exists):
```json
{
  "detail": "Email already registered",
  "code": "EMAIL_EXISTS"
}
```

---

#### POST /auth/login

Authenticate user and get JWT token.

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securepass123"
}
```

**Response 200 OK**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 86400
}
```

**Response 401 Unauthorized**:
```json
{
  "detail": "Invalid email or password",
  "code": "INVALID_CREDENTIALS"
}
```

---

#### POST /auth/logout

Invalidate current token (optional - can be client-side only).

**Headers**: `Authorization: Bearer <token>`

**Response 200 OK**:
```json
{
  "message": "Successfully logged out"
}
```

---

#### GET /auth/me

Get current authenticated user.

**Headers**: `Authorization: Bearer <token>`

**Response 200 OK**:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "created_at": "2025-12-12T10:30:00Z"
}
```

**Response 401 Unauthorized**:
```json
{
  "detail": "Not authenticated",
  "code": "NOT_AUTHENTICATED"
}
```

---

### Tasks

#### GET /tasks

List all tasks for authenticated user.

**Headers**: `Authorization: Bearer <token>`

**Query Parameters**:
- `completed` (optional): Filter by completion status (true/false)
- `limit` (optional): Max results (default: 50, max: 100)
- `offset` (optional): Skip results (default: 0)

**Response 200 OK**:
```json
{
  "tasks": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440001",
      "user_id": "550e8400-e29b-41d4-a716-446655440000",
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false,
      "created_at": "2025-12-12T10:30:00Z",
      "updated_at": "2025-12-12T10:30:00Z"
    }
  ],
  "total": 1,
  "limit": 50,
  "offset": 0
}
```

---

#### POST /tasks

Create a new task.

**Headers**: `Authorization: Bearer <token>`

**Request**:
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

**Response 201 Created**:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2025-12-12T10:30:00Z",
  "updated_at": "2025-12-12T10:30:00Z"
}
```

**Response 400 Bad Request**:
```json
{
  "detail": "Title is required",
  "code": "VALIDATION_ERROR",
  "field": "title"
}
```

---

#### GET /tasks/{id}

Get a specific task by ID.

**Headers**: `Authorization: Bearer <token>`

**Response 200 OK**:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2025-12-12T10:30:00Z",
  "updated_at": "2025-12-12T10:30:00Z"
}
```

**Response 403 Forbidden**:
```json
{
  "detail": "Not authorized to access this task",
  "code": "FORBIDDEN"
}
```

**Response 404 Not Found**:
```json
{
  "detail": "Task not found",
  "code": "NOT_FOUND"
}
```

---

#### PUT /tasks/{id}

Update a task (full update).

**Headers**: `Authorization: Bearer <token>`

**Request**:
```json
{
  "title": "Buy groceries updated",
  "description": "Milk, eggs, bread, butter",
  "completed": true
}
```

**Response 200 OK**:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy groceries updated",
  "description": "Milk, eggs, bread, butter",
  "completed": true,
  "created_at": "2025-12-12T10:30:00Z",
  "updated_at": "2025-12-12T11:00:00Z"
}
```

---

#### PATCH /tasks/{id}

Partial update (typically for toggling completion).

**Headers**: `Authorization: Bearer <token>`

**Request** (toggle completion):
```json
{
  "completed": true
}
```

**Response 200 OK**:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": true,
  "created_at": "2025-12-12T10:30:00Z",
  "updated_at": "2025-12-12T11:00:00Z"
}
```

---

#### DELETE /tasks/{id}

Delete a task.

**Headers**: `Authorization: Bearer <token>`

**Response 204 No Content**: (empty body)

**Response 403 Forbidden**:
```json
{
  "detail": "Not authorized to delete this task",
  "code": "FORBIDDEN"
}
```

**Response 404 Not Found**:
```json
{
  "detail": "Task not found",
  "code": "NOT_FOUND"
}
```

---

## HTTP Status Codes

| Code | Meaning | Usage |
|------|---------|-------|
| 200 | OK | Successful GET, PUT, PATCH |
| 201 | Created | Successful POST |
| 204 | No Content | Successful DELETE |
| 400 | Bad Request | Validation error |
| 401 | Unauthorized | Missing or invalid token |
| 403 | Forbidden | Access denied (wrong user) |
| 404 | Not Found | Resource doesn't exist |
| 409 | Conflict | Duplicate resource |
| 500 | Internal Server Error | Server error |

## Error Response Format

All errors follow this structure:

```json
{
  "detail": "Human-readable error message",
  "code": "MACHINE_READABLE_CODE",
  "field": "optional_field_for_validation_errors"
}
```

## Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| VALIDATION_ERROR | 400 | Input validation failed |
| PASSWORDS_MISMATCH | 400 | Passwords don't match |
| EMAIL_EXISTS | 409 | Email already registered |
| INVALID_CREDENTIALS | 401 | Wrong email or password |
| NOT_AUTHENTICATED | 401 | No or invalid token |
| TOKEN_EXPIRED | 401 | JWT token expired |
| FORBIDDEN | 403 | Access denied |
| NOT_FOUND | 404 | Resource not found |
| INTERNAL_ERROR | 500 | Server error |

## CORS Configuration

```python
origins = [
    "http://localhost:3000",  # Next.js dev
    "http://127.0.0.1:3000",
]
```

## Rate Limiting (Basic)

- 100 requests per minute per IP
- 10 login attempts per minute per IP
