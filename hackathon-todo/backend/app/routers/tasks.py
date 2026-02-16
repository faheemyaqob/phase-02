from fastapi import APIRouter, Depends, HTTPException, status, Path, Query
from typing import List
from uuid import UUID
from sqlmodel import select
from ..schemas import TaskCreate, TaskRead, TaskUpdate
from ..models import Task
from ..deps import get_current_user
from ..db.session import get_session
from sqlmodel.ext.asyncio.session import AsyncSession

router = APIRouter()


@router.get("/{user_id}/tasks", response_model=List[TaskRead])
async def list_tasks(user_id: str = Path(...), limit: int = Query(50), offset: int = Query(0), current_user=Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    if current_user["id"] != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User id mismatch")
    q = select(Task).where(Task.user_id == user_id).limit(limit).offset(offset)
    result = await session.exec(q)
    tasks = result.all()
    return tasks


@router.post("/{user_id}/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(user_id: str, payload: TaskCreate, current_user=Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    if current_user["id"] != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User id mismatch")
    task = Task(user_id=user_id, title=payload.title, description=payload.description)
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task


@router.get("/{user_id}/tasks/{task_id}", response_model=TaskRead)
async def get_task(user_id: str, task_id: UUID, current_user=Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    if current_user["id"] != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User id mismatch")
    q = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = await session.exec(q)
    task = result.one_or_none()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@router.put("/{user_id}/tasks/{task_id}", response_model=TaskRead)
async def update_task(user_id: str, task_id: UUID, payload: TaskUpdate, current_user=Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    if current_user["id"] != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User id mismatch")
    q = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = await session.exec(q)
    task = result.one_or_none()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    if payload.title is not None:
        if payload.title.strip() == "":
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Title cannot be empty")
        task.title = payload.title
    if payload.description is not None:
        task.description = payload.description
    if payload.completed is not None:
        task.completed = payload.completed
    from datetime import datetime
    task.updated_at = datetime.utcnow()
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task


@router.delete("/{user_id}/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(user_id: str, task_id: UUID, current_user=Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    if current_user["id"] != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User id mismatch")
    q = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = await session.exec(q)
    task = result.one_or_none()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    await session.delete(task)
    await session.commit()
    return None


@router.patch("/{user_id}/tasks/{task_id}/complete", response_model=TaskRead)
async def patch_complete(user_id: str, task_id: UUID, payload: dict, current_user=Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    if current_user["id"] != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User id mismatch")
    completed = payload.get("completed")
    if completed is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Missing 'completed' in body")
    q = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = await session.exec(q)
    task = result.one_or_none()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    task.completed = bool(completed)
    from datetime import datetime
    task.updated_at = datetime.utcnow()
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task
