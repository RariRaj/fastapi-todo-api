
from datetime import datetime, timezone
from typing import Annotated

from pydantic import (
    BaseModel,
    ConfigDict,
    StringConstraints,
    field_validator
)


TaskTitle = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=100
    )
]


class TaskCreate(BaseModel):

    model_config = ConfigDict(extra="forbid")

    title: TaskTitle
    description: str | None = None
    completed: bool = False


class TaskUpdate(BaseModel):

    model_config = ConfigDict(extra="forbid")

    title: TaskTitle | None = None
    description: str | None = None
    completed: bool | None = None

    @field_validator("title", "completed")
    @classmethod
    def reject_null(cls, value):

        if value is None:
            raise ValueError("This field cannot be null")

        return value


class TaskResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    completed: bool
    created_at: datetime

    @field_validator("created_at")
    @classmethod
    def ensure_utc(cls, value: datetime):

        if value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)

        return value.astimezone(timezone.utc)
