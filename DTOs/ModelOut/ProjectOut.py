from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict


class ProjectOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    managerId: int
    description: str
    creationDate: date
    status: Literal["open", "completed"]
