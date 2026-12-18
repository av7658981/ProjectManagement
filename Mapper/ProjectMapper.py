from datetime import date

from Models.Project import Project
from DTOs.ModelIn import ProjectIn
from DTOs.ModelOut import ProjectOut


def to_model(dto: ProjectIn, id: int) -> Project:
    return Project(id=id, creationDate=date.today(), **dto.model_dump())


def to_out(model: Project) -> ProjectOut:
    return ProjectOut.model_validate(model)


def to_out_list(models: list[Project]) -> list[ProjectOut]:
    return [to_out(m) for m in models]
