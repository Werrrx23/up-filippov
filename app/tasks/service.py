from datetime import datetime, timezone
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.tasks.models import Task
from app.tasks.schemas import TaskCreate, TaskPriority, TaskStatus, TaskUpdate


def create_task(db: Session, user_id: int, task_data: TaskCreate) -> Task:
    now_utc = datetime.now(timezone.utc).replace(tzinfo=None)
    new_task = Task(
        user_id=user_id,
        title=task_data.title,
        description=task_data.description,
        status=task_data.status,
        priority=task_data.priority,
        due_date=task_data.due_date,
        created_at=now_utc,
        updated_at=now_utc,
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


def get_user_tasks(
    db: Session,
    user_id: int,
    status: TaskStatus | None = None,
    priority: TaskPriority | None = None,
    search: str | None = None,
    limit: int = 20,
    offset: int = 0,
) -> tuple[list[Task], int]:
    query = db.query(Task).filter(Task.user_id == user_id)

    if status is not None:
        query = query.filter(Task.status == status)
    if priority is not None:
        query = query.filter(Task.priority == priority)
    if search is not None:
        escaped_search = (
            search.lower()
            .replace("\\", "\\\\")
            .replace("%", "\\%")
            .replace("_", "\\_")
        )
        query = query.filter(
            func.lower(Task.title).like(f"%{escaped_search}%", escape="\\")
        )

    total = query.count()
    items = (
        query.order_by(Task.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
    return items, total


def get_user_task_by_id(db: Session, user_id: int, task_id: int) -> Task | None:
    return (
        db.query(Task)
        .filter(Task.id == task_id, Task.user_id == user_id)
        .first()
    )


def update_task(db: Session, task: Task, task_data: TaskUpdate) -> Task:
    update_fields = task_data.model_dump(exclude_unset=True)
    for field_name, value in update_fields.items():
        setattr(task, field_name, value)

    task.updated_at = datetime.now(timezone.utc).replace(tzinfo=None)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()
