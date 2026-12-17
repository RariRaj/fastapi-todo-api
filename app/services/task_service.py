
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.models import Task
from app.schemas import TaskCreate, TaskUpdate


# CREATE
def create_task(db: Session, payload: TaskCreate) -> Task:

    task = Task(**payload.model_dump())

    try:
        db.add(task)
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise

    db.refresh(task)

    return task


# READ ALL
def get_tasks(
    db: Session,
    skip: int = 0,
    limit: int = 10
) -> list[Task]:

    statement = (
        select(Task)
        .order_by(Task.id)
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


# READ ONE
def get_task(
    db: Session,
    task_id: int
) -> Task | None:

    return db.get(Task, task_id)


# UPDATE
def update_task(
    db: Session,
    task_id: int,
    payload: TaskUpdate
) -> Task | None:

    task = get_task(db, task_id)

    if task is None:
        return None

    update_data = payload.model_dump(
        exclude_unset=True
    )

    if not update_data:
        return task

    for key, value in update_data.items():
        setattr(task, key, value)

    try:
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise

    db.refresh(task)

    return task


# DELETE
def delete_task(
    db: Session,
    task_id: int
) -> bool:

    task = get_task(db, task_id)

    if task is None:
        return False

    try:
        db.delete(task)
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise

    return True
