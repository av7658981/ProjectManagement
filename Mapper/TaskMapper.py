from datetime import date

from Models.Task import Task
from DTOs.ModelIn import TaskIn
from DTOs.ModelOut import TaskOut


def to_model(dto: TaskIn, id: int) -> Task:
    return Task(id=id, creationDate=date.today(), **dto.model_dump())


def to_out(model: Task) -> TaskOut:
    return TaskOut.model_validate(model)


def to_out_list(models: list[Task]) -> list[TaskOut]:
    return [to_out(m) for m in models]
