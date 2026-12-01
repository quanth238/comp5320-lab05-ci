"""Tasks API with one-based pagination."""

from typing import Annotated

from fastapi import FastAPI, Query

from .models import Task

app = FastAPI(title="Tasks API")
TASKS: list[Task] = [
    Task(id=i, title=f"Task {i}", completed=False) for i in range(1, 121)
]


def select_page(items: list[Task], page: int, size: int) -> list[Task]:
    start = (page - 1) * size
    return items[start : start + size]


@app.get("/tasks")
def list_tasks(
    page: Annotated[int, Query(ge=1, description="Page number, starting at 1.")] = 1,
    size: Annotated[int, Query(ge=1, le=100, description="Tasks per page.")] = 50,
) -> list[Task]:
    """Return one page of tasks, or an empty list past the end."""
    return select_page(TASKS, page, size)
