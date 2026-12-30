import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    id: int
    title: str


class InvalidTaskId(ValueError):
    """Идентификатор не соответствует контракту демонстрационного API."""


def find_task(raw_id: str) -> Task | None:
    if not re.fullmatch(r"[1-9][0-9]{0,8}", raw_id):
        raise InvalidTaskId()

    task_id = int(raw_id)

    if task_id != 1:
        return None

    return Task(
        id=task_id,
        title="Demo",
    )
