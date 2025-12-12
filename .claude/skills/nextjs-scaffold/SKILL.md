---
name: nextjs-scaffold
description: "Generate Next.js 14 App Router components, pages, layouts, and API routes. Uses TypeScript and Tailwind CSS with server/client component patterns. Use when building frontend interfaces."
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
---

# Next.js Scaffold Skill

## What This Does
Provides templates and patterns for building Next.js 14+ applications with App Router, TypeScript, and Tailwind CSS.

## When to Use This
- Creating new pages and layouts
- Building reusable components
- Setting up API client
- Implementing authentication flows

## Project Structure
```
frontend/
├── app/
│   ├── layout.tsx
│   ├── page.tsx
│   ├── globals.css
│   └── (routes)/
│       └── tasks/
│           └── page.tsx
├── components/
│   ├── ui/
│   │   ├── Button.tsx
│   │   └── Input.tsx
│   └── features/
│       └── TaskList.tsx
├── lib/
│   ├── api.ts
│   └── auth.ts
├── types/
│   └── task.ts
└── public/
```

## Templates

### app/layout.tsx
```typescript
import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'Todo App',
  description: 'Manage your tasks efficiently',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className={inter.className}>{children}</body>
    </html>
  )
}
```

### app/page.tsx
```typescript
import { TaskList } from '@/components/features/TaskList'

export default function Home() {
  return (
    <main className="min-h-screen p-8 bg-gray-50">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">My Tasks</h1>
        <TaskList />
      </div>
    </main>
  )
}
```

### components/features/TaskList.tsx
```typescript
'use client'

import { useState, useEffect } from 'react'
import { api } from '@/lib/api'
import type { Task } from '@/types/task'

export function TaskList() {
  const [tasks, setTasks] = useState<Task[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchTasks = async () => {
      try {
        const data = await api.getTasks()
        setTasks(data)
      } catch (error) {
        console.error('Failed to fetch tasks:', error)
      } finally {
        setLoading(false)
      }
    }
    fetchTasks()
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <ul className="space-y-2">
      {tasks.map((task) => (
        <li key={task.id} className="p-4 bg-white rounded shadow">
          <span className={task.completed ? 'line-through' : ''}>
            {task.title}
          </span>
        </li>
      ))}
    </ul>
  )
}
```

### lib/api.ts
```typescript
import type { Task, TaskCreate } from '@/types/task'

const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api'

async function fetchWithAuth(url: string, options: RequestInit = {}) {
  const token = localStorage.getItem('token')
  const headers = {
    'Content-Type': 'application/json',
    ...(token && { Authorization: `Bearer ${token}` }),
    ...options.headers,
  }

  const response = await fetch(`${API_BASE}${url}`, { ...options, headers })

  if (!response.ok) {
    throw new Error(`API error: ${response.status}`)
  }

  return response.json()
}

export const api = {
  getTasks: (userId: string): Promise<Task[]> =>
    fetchWithAuth(`/${userId}/tasks`),

  createTask: (userId: string, task: TaskCreate): Promise<Task> =>
    fetchWithAuth(`/${userId}/tasks`, {
      method: 'POST',
      body: JSON.stringify(task),
    }),

  updateTask: (userId: string, id: number, task: Partial<Task>): Promise<Task> =>
    fetchWithAuth(`/${userId}/tasks/${id}`, {
      method: 'PUT',
      body: JSON.stringify(task),
    }),

  deleteTask: (userId: string, id: number): Promise<void> =>
    fetchWithAuth(`/${userId}/tasks/${id}`, { method: 'DELETE' }),

  completeTask: (userId: string, id: number): Promise<Task> =>
    fetchWithAuth(`/${userId}/tasks/${id}/complete`, { method: 'PATCH' }),
}
```

### types/task.ts
```typescript
export interface Task {
  id: number
  user_id: string
  title: string
  description?: string
  completed: boolean
  created_at: string
  updated_at: string
}

export interface TaskCreate {
  title: string
  description?: string
}

export interface TaskUpdate {
  title?: string
  description?: string
}
```

## Conventions
- Server Components by default
- `'use client'` only for interactivity
- Props typed with interfaces
- Tailwind CSS for styling
- API client in `lib/api.ts`
