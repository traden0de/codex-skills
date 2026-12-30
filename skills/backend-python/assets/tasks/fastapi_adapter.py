from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from tasks_core import InvalidTaskId, find_task


class TaskView(BaseModel):
    id: int
    title: str


class ErrorView(BaseModel):
    code: str


app = FastAPI()


@app.get(
    "/tasks/{task_id}",
    response_model=TaskView,
    responses={
        400: {"model": ErrorView},
        404: {"model": ErrorView},
    },
)
def get_task(task_id: str) -> TaskView | JSONResponse:
    try:
        task = find_task(task_id)
    except InvalidTaskId:
        return JSONResponse(
            status_code=400,
            content={"code": "invalid_id"},
        )

    if task is None:
        return JSONResponse(
            status_code=404,
            content={"code": "task_not_found"},
        )

    return TaskView(
        id=task.id,
        title=task.title,
    )
