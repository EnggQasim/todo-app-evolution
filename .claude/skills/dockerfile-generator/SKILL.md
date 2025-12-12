---
name: dockerfile-generator
description: "Generate multi-stage Dockerfiles optimized for Python (FastAPI) and Node.js (Next.js) applications. Includes security best practices. Use when containerizing applications."
allowed-tools:
  - Read
  - Write
  - Edit
---

# Dockerfile Generator Skill

## What This Does
Provides optimized Dockerfile templates for Python and Node.js applications with multi-stage builds and security best practices.

## When to Use This
- Containerizing FastAPI backends
- Containerizing Next.js frontends
- Setting up docker-compose for local development
- Creating production-ready images

## Templates

### Python FastAPI Dockerfile
```dockerfile
# Build stage
FROM python:3.13-slim AS builder

WORKDIR /app

# Install UV package manager
RUN pip install --no-cache-dir uv

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Create virtual environment and install dependencies
RUN uv venv /app/.venv && \
    . /app/.venv/bin/activate && \
    uv sync --frozen --no-dev

# Production stage
FROM python:3.13-slim

WORKDIR /app

# Create non-root user
RUN groupadd -r appgroup && useradd -r -g appgroup appuser

# Copy virtual environment from builder
COPY --from=builder /app/.venv /app/.venv

# Copy application code
COPY . .

# Set environment variables
ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Change ownership and switch to non-root user
RUN chown -R appuser:appgroup /app
USER appuser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"

# Run application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Next.js Dockerfile
```dockerfile
# Dependencies stage
FROM node:20-alpine AS deps
RUN apk add --no-cache libc6-compat
WORKDIR /app

COPY package.json package-lock.json* ./
RUN npm ci

# Build stage
FROM node:20-alpine AS builder
WORKDIR /app

COPY --from=deps /app/node_modules ./node_modules
COPY . .

# Set environment variables for build
ENV NEXT_TELEMETRY_DISABLED=1
ENV NODE_ENV=production

RUN npm run build

# Production stage
FROM node:20-alpine AS runner
WORKDIR /app

ENV NODE_ENV=production
ENV NEXT_TELEMETRY_DISABLED=1

# Create non-root user
RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs

# Copy built assets
COPY --from=builder /app/public ./public
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static

USER nextjs

EXPOSE 3000

ENV PORT=3000
ENV HOSTNAME="0.0.0.0"

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD wget --no-verbose --tries=1 --spider http://localhost:3000/ || exit 1

CMD ["node", "server.js"]
```

### Docker Compose (Development)
```yaml
version: '3.8'

services:
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - BETTER_AUTH_SECRET=${BETTER_AUTH_SECRET}
    volumes:
      - ./backend:/app
    depends_on:
      - db
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://backend:8000/api
    volumes:
      - ./frontend:/app
      - /app/node_modules
    depends_on:
      - backend

  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=todo
      - POSTGRES_PASSWORD=todopassword
      - POSTGRES_DB=todo
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

volumes:
  postgres_data:
```

### .dockerignore
```
# Python
__pycache__/
*.py[cod]
*$py.class
.venv/
venv/
.pytest_cache/
.mypy_cache/

# Node
node_modules/
.next/
out/
npm-debug.log*

# Git
.git/
.gitignore

# IDE
.vscode/
.idea/

# Environment
.env
.env.local
.env*.local

# Tests
tests/
coverage/

# Documentation
*.md
docs/

# Build artifacts
dist/
build/
```

## Security Checklist
- [ ] Multi-stage builds to minimize image size
- [ ] Non-root user in production images
- [ ] No secrets in image layers
- [ ] .dockerignore excludes sensitive files
- [ ] Health checks defined
- [ ] Specific base image tags (not `latest`)
- [ ] Minimal base images (alpine/slim)

## Build Commands
```bash
# Build backend
docker build -t todo-backend ./backend

# Build frontend
docker build -t todo-frontend ./frontend

# Run with compose
docker-compose up -d

# View logs
docker-compose logs -f
```

## Conventions
- Use multi-stage builds
- Pin base image versions
- Run as non-root user
- Include health checks
- Use .dockerignore
- Environment variables for config
