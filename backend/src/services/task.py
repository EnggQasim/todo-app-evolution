"""Task service."""

from datetime import datetime
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import func, select

from src.models.task import Task
from src.schemas.task import TaskCreate, TaskUpdate


async def create_task(
    session: AsyncSession, user_id: UUID, task_data: TaskCreate
) -> Task:
    """Create a new task for a user."""
    task = Task(
        user_id=user_id,
        title=task_data.title,
        description=task_data.description,
    )
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task


async def get_task(session: AsyncSession, task_id: UUID) -> Task | None:
    """Get a task by ID."""
    statement = select(Task).where(Task.id == task_id)
    result = await session.execute(statement)
    return result.scalar_one_or_none()


async def get_user_tasks(
    session: AsyncSession,
    user_id: UUID,
    completed: bool | None = None,
    limit: int = 50,
    offset: int = 0,
) -> tuple[list[Task], int]:
    """
    Get all tasks for a user with optional filtering.

    Returns:
        Tuple of (tasks, total_count)
    """
    # Base query
    statement = select(Task).where(Task.user_id == user_id)

    # Apply completed filter if provided
    if completed is not None:
        statement = statement.where(Task.completed == completed)

    # Get total count
    count_statement = select(func.count()).select_from(
        statement.subquery()
    )
    count_result = await session.execute(count_statement)
    total = count_result.scalar() or 0

    # Apply pagination and ordering
    statement = statement.order_by(Task.created_at.desc()).offset(offset).limit(limit)

    result = await session.execute(statement)
    tasks = list(result.scalars().all())

    return tasks, total


async def update_task(
    session: AsyncSession, task: Task, task_data: TaskUpdate
) -> Task:
    """Update a task."""
    update_data = task_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(task, field, value)

    task.updated_at = datetime.utcnow()

    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task


async def delete_task(session: AsyncSession, task: Task) -> None:
    """Delete a task."""
    await session.delete(task)
    await session.commit()
